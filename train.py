"""Opens a window to watch the AI play, or to play yourself. The training itself is in ppo.py."""
import argparse
import numpy as np
from simulation.environment import WAIT, training_environemnt
from simulation.attributes import LEVEL_WORLDS, load_attributes
from simulation.challenges import CHALLENGES
from simulation.game import RANDOM_LEVEL

RANDOM_MOVES = "random moves"

# The name of a run and how it did on the test levels, such as "run_003 (79% wins)"
def describe(path, run):
    wins, _ = run["scores"].get(RANDOM_LEVEL, (None, None))
    return path.stem if wins is None else f"{path.stem} ({wins:.0%} wins)"

# Returns a function that picks an action, and what to call it in the window: a trained model if there is one,
# otherwise random allowed moves. Without a name, it uses the best model on the leaderboard.
def load_player(env, use_random, name=None):
    def random_move(obs):
        return env.action_space.sample(mask=env.action_masks().astype(np.int8))
    
    if use_random:
        print("Playing random moves")
        return random_move, RANDOM_MOVES
    
    # Imported here because it is slow, and only needed for a trained model
    import torch
    from learning.runs import find_run, fits_game, load_model, ranked_runs, read_run
    if name:
        path = find_run(name)
        run = read_run(path)
        if not fits_game(run):
            raise SystemExit(f"{path.stem} was made for a different version of the game, so it can't play this one.")
    else:
        runs = [(path, run) for path, run in ranked_runs() if fits_game(run)]
        if not runs:
            print("No trained model for this version of the game yet, so playing random moves. Train one with: python ppo.py")
            return random_move, RANDOM_MOVES
        path, run = runs[0]
    
    # The model only looks at one game here, which is quickest without splitting the work up
    torch.set_num_threads(1)
    print(f"Playing the trained model {describe(path, run)}")
    model = load_model(run)
    return lambda obs: model.pick_action(obs, env.action_masks()), describe(path, run)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Watch the AI play, or play yourself.")
    parser.add_argument("--random", action="store_true", help="play random moves instead of the trained model")
    parser.add_argument("--model", help="model to play, such as run_001 (default: the best one on the leaderboard)")
    parser.add_argument("--level", choices=[*load_attributes("levels"), *LEVEL_WORLDS, *CHALLENGES, RANDOM_LEVEL], default=RANDOM_LEVEL, help="level to play, a world for random levels in it, or a kind of special level such as conveyor (default: a new random level every game, going from world to world)")
    args = parser.parse_args()
    
    # Imported here because training doesn't need a window
    from display.window import Window
    env = training_environemnt(level=args.level)
    player, player_name = load_player(env, args.random, args.model)
    window = Window(env, player_name=player_name)
    
    # Runs until the window is closed. The result stays on screen until someone starts a new level.
    while True:
        # A person's moves happen as soon as they click, so the step itself does nothing
        action = WAIT if window.controls.playing else player(env.get_observations())
        window.play_step(action)
