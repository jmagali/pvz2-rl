"""Trains the model with PPO (Proximal Policy Optimization).

Each round plays some games, checks which moves turned out better than the model expected, and makes
those moves a bit more likely. No window is opened, so the games run as fast as the processor allows.
Only --watch opens one, which shows all the games but slows them down.
"Proximal" means each round may only change the model a little.
"""
import argparse
import signal
import sys
import time
from collections import deque
import numpy as np
import torch
from simulation.game import RANDOM_LEVEL, WON, load_attributes
from learning.model import PlantModel, to_layers
from learning.games import add_games, record_of, start_games
from learning.progress import RunsProgress, report, say
from simulation.pieces import TICK_SECONDS
from learning.runs import LEADERBOARD, MODELS, find_run, fits_game, latest_run, load_model, new_run_path, ranked_runs, read_run, save_run, write_leaderboard
from simulation.environment import DISCOUNT, TICKS_PER_STEP, training_environemnt

# Steps in a new run, over all games. An estimate: with graves and water, 2 runs were at 32% and 45% test wins after 344,000
# steps, where an easier version of the game was at 60%. That one had 73% after 516,000 steps and 78% after 1.1 million.
DEFAULT_STEPS = 5_000_000
# Steps played in each game before every update
ROUND_STEPS = 256
# Games played side by side. With fewer, a couple of lucky or unlucky levels can push the model the wrong way.
GAMES = 48
# The share of random training levels that are at night. The tests keep the normal share (NIGHT_SHARE in levels.py), so that
# scores still compare. With the normal share, 3 runs of 5 million steps won almost every day level and 5% to 20% at night.
TRAINING_NIGHT_SHARE = 0.5
# Between 0 and 1. Lower trusts the model's own guesses more, higher trusts what really happened more.
# Together with DISCOUNT it decides how far back a move gets credit: about 33 game seconds with 0.99, and 9 with 0.95.
# A sunflower takes 24 seconds to make its first sun, and with 0.95 some runs gave up on them.
GAE_LAMBDA = 0.99
EPOCHS = 4              # Times each round's steps are reused
BATCH_SIZE = 512
LEARNING_RATE = 3e-4
CLIP = 0.2              # How far the chance of a move may shift in one round
# Rewards keeping several options open. It shrinks during a run, to try many moves early on and settle later.
FIRST_ENTROPY_BONUS, LAST_ENTROPY_BONUS = 0.01, 0.001
# A round's steps are no longer reused once the model differs this much (KL divergence) from the one that played them
MAX_KL = 0.02
VALUE_WEIGHT = 0.5
MAX_GRADIENT = 0.5

# These levels use seeds that training never uses. The best model of a run is picked on the first group.
# The leaderboard uses the second, because the picked model may just have been lucky on the first.
PICK_SEEDS = range(1_000_000, 1_000_200)
TEST_SEEDS = range(2_000_000, 2_000_300)
PICK_EVERY = 7          # Rounds

# How much better each move went than expected, with shape (steps, games).
# "values" is what the model expected at each step, plus one extra row for the step after the last.
def advantages_of(rewards, values, ended):
    advantages = torch.zeros_like(rewards)
    following = torch.zeros_like(rewards[0])
    for t in reversed(range(len(rewards))):
        # Nothing carries over from the next step if the game ended here
        going = 1 - ended[t]
        surprise = rewards[t] + DISCOUNT * values[t + 1] * going - values[t]
        following = surprise + DISCOUNT * GAE_LAMBDA * going * following
        advantages[t] = following
    return advantages

class Games:
    """Several games played side by side, so the model can pick all their moves at once."""
    def __init__(self, envs, seed):
        self.envs = envs
        self.layers = [to_layers(env.reset(seed=seed + i)[0]) for i, env in enumerate(envs)]
        self.totals = [0.0] * len(envs)
        # (reward, won, seconds) of the latest finished games
        self.finished = deque(maxlen=100)
        # What happened in the finished games that aren't saved yet
        self.records = []
        # The window that shows these games with --watch
        self.window = None
    
    def look(self):
        return torch.from_numpy(np.stack(self.layers)), torch.from_numpy(np.stack([env.action_masks() for env in self.envs]))
    
    # Plays one step in every game. Finished games start again right away.
    def step(self, actions, model):
        rewards, ended = torch.zeros(len(self.envs)), torch.zeros(len(self.envs))
        # The same as step() of the environment, but with the ticks of all games side by side, so the window can show them
        for env, action in zip(self.envs, actions):
            env.start_step(int(action))
        for _ in range(TICKS_PER_STEP):
            for env in self.envs:
                env.game.tick()
            if self.window:
                self.window.tick()
        
        for i, env in enumerate(self.envs):
            obs, reward, terminated, truncated, info = env.finish_step()
            self.totals[i] += reward
            if truncated:
                # The game was cut off rather than lost, so add what the model expected to still get
                with torch.no_grad():
                    _, value = model(torch.from_numpy(to_layers(obs))[None], torch.from_numpy(env.action_masks())[None])
                reward += DISCOUNT * float(value)
            if terminated or truncated:
                self.finished.append((self.totals[i], info["status"] == WON, info["seconds"]))
                self.records.append(record_of(env.game))
                self.totals[i] = 0.0
                obs, _ = env.reset()
            
            rewards[i] = reward
            ended[i] = terminated or truncated
            self.layers[i] = to_layers(obs)
        return rewards, ended

# Plays one round and returns everything the update needs, with the steps of all games in one long list
@torch.no_grad()
def play_round(model, games):
    steps = []
    for _ in range(ROUND_STEPS):
        layers, masks = games.look()
        scores, values = model(layers, masks)
        chances = torch.distributions.Categorical(logits=scores)
        actions = chances.sample()
        rewards, ended = games.step(actions, model)
        steps.append((layers, masks, actions, chances.log_prob(actions), values, rewards, ended))
    
    layers, masks, actions, log_chances, values, rewards, ended = (torch.stack(part) for part in zip(*steps))
    last_values = model(*games.look())[1]
    advantages = advantages_of(rewards, torch.cat((values, last_values[None])), ended)
    # What the model should have expected
    targets = advantages + values
    return [part.flatten(0, 1) for part in (layers, masks, actions, log_chances, advantages, targets)]

# The default for "busy" below, which is called often with (text, how much is done, how much there is in all).
# With --watch it keeps the window going, because nothing else can happen there while the model learns or is tested.
def not_watching(text, done, total):
    pass

# Improves the model with one round of steps. Returns the average entropy (how undecided the model is)
# and the last KL divergence (how far the model moved from the one that played the round).
def update(model, optimizer, data, entropy_bonus, busy=not_watching):
    entropies = []
    for epoch in range(EPOCHS):
        for number, batch in enumerate(torch.randperm(len(data[0])).split(BATCH_SIZE)):
            busy("Learning from this round", epoch * len(data[0]) + number * BATCH_SIZE, EPOCHS * len(data[0]))
            layers, masks, actions, old_log_chances, advantages, targets = (part[batch] for part in data)
            scores, values = model(layers, masks)
            log_chances = scores.log_softmax(1)
            chosen = log_chances.gather(1, actions[:, None]).squeeze(1)
            # Moves that aren't allowed have a chance of 0, so leave them out instead of multiplying 0 by infinity
            entropy = -(log_chances.exp() * log_chances.masked_fill(~masks, 0)).sum(1).mean()
            
            advantages = (advantages - advantages.mean()) / (advantages.std() + 1e-8)
            # How much more likely the move is now than when it was played. Going past the clip earns nothing extra.
            change = chosen - old_log_chances
            ratio = change.exp()
            kl = (ratio - 1 - change).mean().item()
            if kl > MAX_KL:
                return float(np.mean(entropies)), kl
            
            policy_loss = -torch.min(ratio * advantages, ratio.clamp(1 - CLIP, 1 + CLIP) * advantages).mean()
            value_loss = (values - targets).pow(2).mean()
            loss = policy_loss + VALUE_WEIGHT * value_loss - entropy_bonus * entropy
            
            optimizer.zero_grad()
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), MAX_GRADIENT)
            optimizer.step()
            entropies.append(entropy.item())
    return float(np.mean(entropies)), kl

# Plays one level for each seed, and returns the win rate and the average reward.
# "records" is a list that gets what happened in each game, in the order of the seeds.
@torch.no_grad()
def test_model(model, seeds, level, best_move=False, busy=not_watching, records=None):
    # A generator of its own keeps the test repeatable, and leaves the randomness of training alone
    generator = torch.Generator().manual_seed(0)
    playing = []
    for seed in seeds:
        env = training_environemnt(level=level)
        playing.append((env, to_layers(env.reset(seed=seed)[0])))
    envs = [env for env, _ in playing]
    
    wins, total = 0, 0.0
    while playing:
        busy("Testing on new levels", len(seeds) - len(playing), len(seeds))
        layers = torch.from_numpy(np.stack([layers for _, layers in playing]))
        masks = torch.from_numpy(np.stack([env.action_masks() for env, _ in playing]))
        scores, _ = model(layers, masks)
        actions = scores.argmax(1) if best_move else torch.multinomial(scores.softmax(1), 1, generator=generator).squeeze(1)
        
        still_playing = []
        for (env, _), action in zip(playing, actions):
            obs, reward, terminated, truncated, info = env.step(int(action))
            total += reward
            if terminated or truncated:
                wins += info["status"] == WON
            else:
                still_playing.append((env, to_layers(obs)))
        playing = still_playing
    if records is not None:
        records += [{"level": number} | record_of(env.game) for number, env in enumerate(envs, 1)]
    return wins / len(seeds), total / len(seeds)

# Tests the best model of a run on random levels and on level_1, so that all runs can be compared
def test_levels(run, busy=not_watching):
    model, games = load_model(run), []
    run["scores"] = {
        RANDOM_LEVEL: test_model(model, TEST_SEEDS, RANDOM_LEVEL, busy=busy, records=games),
        "level_1": test_model(model, TEST_SEEDS, "level_1", busy=busy)
    }
    run["test_games"] = games

def describe(scores):
    return ", ".join(f"{level} wins {wins:.0%} (reward {reward:.2f})" for level, (wins, reward) in scores.items())

# A copy, because the model's own weights keep changing during training
def copy_weights(model):
    return {name: weights.clone() for name, weights in model.state_dict().items()}

# Starts a new run, or continues the one at resume_path. Without steps, a run that was stopped early finishes its plan.
# "say" prints how it is going, or reports it to train_several.
def train(steps=None, seed=None, number_of_games=GAMES, level=None, resume_path=None, folder=MODELS, say=say, watch=False):
    run = read_run(resume_path) if resume_path else None
    path = resume_path or new_run_path(folder)
    level = level or (run["level"] if run else RANDOM_LEVEL)
    
    if seed is None:
        # Every new run gets a seed of its own, otherwise it would repeat the previous run exactly
        seed = run["seed"] if run else int(path.stem.removeprefix("run_"))
    
    steps_before = run["steps"] if run else 0
    torch.manual_seed(seed + steps_before)
    envs = [training_environemnt(level=level, night_share=TRAINING_NIGHT_SHARE) for _ in range(number_of_games)]
    # Counting the earlier steps gives a resumed run new levels instead of the ones it started with
    games = Games(envs, seed * 1000 + steps_before // ROUND_STEPS)
    model = PlantModel(layers=len(games.layers[0]), choices=envs[0].choices)
    optimizer = torch.optim.Adam(model.parameters(), lr=LEARNING_RATE, eps=1e-5)
    round_size = ROUND_STEPS * number_of_games
    busy = not_watching
    if watch:
        # Imported here because training doesn't need a window
        from display.watch import TrainingWindow
        games.window = TrainingWindow(path.stem, games, ROUND_STEPS)
        busy = games.window.busy
    
    if run:
        if run["settings"] != model.settings:
            raise SystemExit(f"{path.stem} was made for a different version of the game, so it can't be resumed.")
        model.load_state_dict(run["latest"])
        if run["optimizer"]:
            optimizer.load_state_dict(run["optimizer"])
        # The levels may have changed since it was saved, so test its best model again
        print(f"Resuming {path.stem}. Testing its best model first...", flush=True)
        run["picked"] = test_model(load_model(run), PICK_SEEDS, level, busy=busy)
        print(f"  {describe({level: run['picked']})}", flush=True)
    else:
        run = {
            "settings": model.settings, "weights": copy_weights(model), "picked": None, "scores": {}, "test_games": [],
            "steps": 0, "schedule": (0, 0), "history": []
        }
        start_games(path)
    
    if steps is not None or run["schedule"][1] - run["steps"] < round_size:
        # Whole rounds only, so a finished run has no steps left over
        length = max((steps or DEFAULT_STEPS) // round_size, 1) * round_size
        run["schedule"] = (run["steps"], run["steps"] + length)
    first, last = run["schedule"]
    rounds = (last - run["steps"]) // round_size
    run["level"], run["seed"] = level, seed
    
    def save():
        run.update(latest=model.state_dict(), optimizer=optimizer.state_dict(), saved=time.time())
        save_run(path, run)
        # Only now, so that a resumed run doesn't have games from steps that were never saved
        add_games(path, games.records)
        games.records.clear()
    
    # Saving right away keeps the name, in case another run starts at the same time
    save()
    
    # Ctrl+C only sets this, so that the round can finish before everything is saved
    stopping = False
    def stop(signal_number, frame):
        nonlocal stopping
        stopping = True
        # Pressing it again quits right away
        signal.signal(signal.SIGINT, signal.default_int_handler)
        say("\nStopping: finishing this round, then testing and saving. Press Ctrl+C again to quit without saving.")
    previous_handler = signal.signal(signal.SIGINT, stop)
    
    start = time.perf_counter()
    say(f"{path.stem}: {sum(p.numel() for p in model.parameters()):,} weights, {rounds} rounds of {round_size} steps. Press Ctrl+C to stop and save.",
        name=path.stem, rounds=rounds, round_size=round_size, state="playing")
    
    entropy = None
    for i in range(1, rounds + 1):
        if watch:
            games.window.start_round(i, rounds, run["steps"], last, entropy)
        # Smaller changes towards the end help the model settle
        progress = (run["steps"] - first) / (last - first)
        optimizer.param_groups[0]["lr"] = LEARNING_RATE * (1 - progress)
        entropy_bonus = FIRST_ENTROPY_BONUS + (LAST_ENTROPY_BONUS - FIRST_ENTROPY_BONUS) * progress
        data = play_round(model, games)
        entropy, kl = update(model, optimizer, data, entropy_bonus, busy)
        run["steps"] += round_size
        for game in games.records:
            game.setdefault("steps", run["steps"])
        
        rewards, wins, seconds = np.mean(games.finished, axis=0) if games.finished else (np.nan,) * 3
        speed = i * round_size / (time.perf_counter() - start)
        say(f"{path.stem}  round {i:4}  wins {wins:4.0%}  reward {rewards:5.2f}  level {seconds:4.0f}s  entropy {entropy:.2f}  kl {kl:.3f}  {speed:,.0f} steps/s ({speed * TICKS_PER_STEP * TICK_SECONDS:,.0f}x real time)",
            round=i, wins=float(wins), reward=float(rewards), entropy=entropy, speed=speed)
        
        score = None
        if i % PICK_EVERY == 0 or i == rounds or stopping:
            say(state="testing new levels")
            # The best model is picked on the level it trains on
            score = test_model(model, PICK_SEEDS, level, busy=busy)
            best = run["picked"] is None or score > run["picked"]
            if best:
                # The old test scores belong to the previous best model
                run["weights"], run["picked"], run["scores"], run["test_games"] = copy_weights(model), score, {}, []
            say(f"{path.stem}  new levels: {describe({level: score})}{'  best so far' if best else ''}",
                test_wins=float(score[0]), best_wins=float(run["picked"][0]), state="playing")
        run["history"].append([run["steps"], *(round(float(number), 4) for number in (wins, rewards, entropy, kl, *(score or ())))])
        if score:
            save()
        if stopping:
            break
    
    say("Testing the best model for the leaderboard...", state="leaderboard test")
    test_levels(run, busy)
    if watch:
        games.window.close()
    save()
    signal.signal(signal.SIGINT, previous_handler)
    result = f"Saved {path}\n  best model: {describe(run['scores'])}\n  all models: {path.parent / LEADERBOARD}"
    if run["steps"] < last:
        result += f"\n  continue with: python ppo.py --resume {path.stem}"
    say(result, state="stopped, saved" if run["steps"] < last else "saved")

# Trains several new runs side by side, each in its own process, and prints the average and the worst.
# Runs with the same settings can end up far apart, so a single one says little about a change.
def train_several(number, options, folder=MODELS):
    progress = RunsProgress(number)
    # Ctrl+C reaches every run by itself, and each one tests and saves before it stops
    previous_handler = signal.signal(signal.SIGINT, progress.press_stop)
    progress.train([sys.executable, __file__, "--report", *options])
    signal.signal(signal.SIGINT, previous_handler)
    
    print()
    wins = {}
    for run in progress.runs:
        path = folder / f"{run.name}.pt"
        saved = read_run(path) if path.exists() else None
        if saved and saved["scores"]:
            wins[run.name] = saved["scores"][RANDOM_LEVEL][0]
        print(f"{run.name}: {describe(saved['scores']) if saved and saved['scores'] else run.state}{' before it was tested' if run.state == 'quit' else ''}")
        if run.messages and run.state != "quit":
            print("  it printed:\n    " + "\n    ".join(run.messages))
        if saved and saved["steps"] < saved["schedule"][1]:
            print(f"  continue with: python ppo.py --resume {run.name}")
    
    print("\nWins on random test levels: " + (", ".join(f"{name} {share:.0%}" for name, share in wins.items()) or "none"))
    if wins:
        print(f"  average {np.mean(list(wins.values())):.0%}, worst {min(wins.values()):.0%}")
    if len(wins) < number:
        print(f"  {number - len(wins)} of {number} runs did not finish")
    print(f"  all models: {folder / LEADERBOARD}")

# Tests every saved model again, for when the levels or the game have changed
def rank_again(folder=MODELS):
    for path, run in ranked_runs(folder):
        if not fits_game(run):
            print(f"{path.stem}: made for a different version of the game, skipped")
            continue
        test_levels(run)
        save_run(path, run)
        print(f"{path.stem}: {describe(run['scores'])}", flush=True)
    if folder.exists():
        write_leaderboard(folder)
        print("\n" + (folder / LEADERBOARD).read_text(encoding="utf-8"))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train the model. Press Ctrl+C to stop and save.")
    parser.add_argument("--resume", nargs="?", const="", metavar="MODEL",
                        help="continue a saved model, such as run_001 (without a name: the one trained last)")
    parser.add_argument("--rank", action="store_true", help="test all saved models again and update the leaderboard, without training")
    parser.add_argument("--steps", type=int,
                        help=f"steps to play, over all games (default: {DEFAULT_STEPS:,}, or what is left when resuming a run that was stopped)")
    parser.add_argument("--seed", type=int, help="the same number repeats the same training run, if --threads and --envs are the same too (default: the number of the run)")
    parser.add_argument("--envs", type=int, default=GAMES, help="games played side by side")
    parser.add_argument("--runs", type=int, default=1, help="train this many new runs side by side, and show their average and worst")
    parser.add_argument("--watch", action="store_true", help="show all the games in a window while training, which makes it slower")
    parser.add_argument("--threads", type=int, default=8, help="processor threads to use, shared by all runs")
    parser.add_argument("--level", choices=[RANDOM_LEVEL, *load_attributes("levels")],
                        help="random makes up a new level for every game, a name repeats that level (default: random, or the same as before when resuming)")
    # Only for train_several, which reads what its runs print
    parser.add_argument("--report", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.runs > 1 and (args.resume is not None or args.seed is not None or args.rank):
        parser.error("--runs only starts new runs, so it can't be combined with --resume, --seed or --rank")
    
    if args.watch and args.rank:
        parser.error("--watch shows the training, so it can't be combined with --rank")
    
    torch.set_num_threads(args.threads)
    if args.rank:
        rank_again()
    elif args.runs > 1:
        options = ["--threads", str(max(args.threads // args.runs, 1)), "--envs", str(args.envs)]
        if args.steps is not None:
            options += ["--steps", str(args.steps)]
        if args.level:
            options += ["--level", args.level]
        if args.watch:
            options.append("--watch")
        train_several(args.runs, options)
    else:
        resume_path = None
        if args.resume is not None:
            resume_path = find_run(args.resume) if args.resume else latest_run()
        train(args.steps, args.seed, args.envs, args.level, resume_path, say=report if args.report else say, watch=args.watch)
