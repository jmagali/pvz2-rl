"""Saves training runs in the models folder, one file per run, and ranks them in models/leaderboard.txt."""
import csv
import os
import time
from functools import lru_cache
from pathlib import Path
import torch
from simulation.game import RANDOM_LEVEL
from learning.model import PlantModel, to_layers

MODELS = Path(__file__).parent.parent / "models"
LEADERBOARD = "leaderboard.txt"
# Columns of the .csv file next to each run, with one line per round
HISTORY = ("steps", "wins", "reward", "entropy", "kl", "test_wins", "test_reward")

# A run is a dictionary with:
#   settings   shape of the network
#   weights    the best model so far, which is the one that plays
#   picked     how that model did on the levels used to pick it: (share won, average reward), or None
#   scores     how it did on the test levels: {level: (share won, average reward)}. Empty until it is tested.
#   test_games what happened in each game of the test on random levels, see games.py. Empty until it is tested.
#   latest     the weights where training stopped, which is where it continues from
#   optimizer  what the optimizer remembers, or None
#   level      the level it trains on
#   steps      steps trained in total
#   schedule   (first step, last step) of the current stretch of training
#   seed       decides the starting weights, the training levels and the random moves
#   history    one row per round, with the columns in HISTORY
#   saved      when it was last trained, in seconds since 1970
def read_run(path):
    run = torch.load(path, weights_only=True)
    # Models saved before runs existed only have settings and weights
    older = {
        "scores": {}, "test_games": [], "latest": run["weights"], "optimizer": None, "level": RANDOM_LEVEL,
        "steps": 0, "schedule": (0, 0), "picked": None, "seed": 0, "history": [], "saved": path.stat().st_mtime
    }
    return older | run

# Windows refuses to replace a file while another program reads it, such as a second training run.
# That only takes a moment, so try again for up to 10 seconds.
def replace_file(temporary, path):
    for _ in range(100):
        try:
            return os.replace(temporary, path)
        except PermissionError:
            time.sleep(0.1)
    os.replace(temporary, path)

# Writes to a temporary file first, so stopping halfway cannot damage a saved run
def save_run(path, run):
    path.parent.mkdir(exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    torch.save(run, temporary)
    replace_file(temporary, path)
    write_history(path, run)
    write_leaderboard(path.parent)

def write_history(path, run):
    if not run["history"]:
        return
    try:
        with open(path.with_suffix(".csv"), "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(HISTORY)
            writer.writerows(run["history"])
    except PermissionError:
        # Excel locks files it has open. The run keeps the history too, so the next save writes all of it.
        print(f"Can't write {path.stem}.csv while another program has it open")

# The shape a network needs for the current game. It changes when plants or observations are added.
@lru_cache(maxsize=None)
def game_settings():
    # Imported here because only this needs it
    from simulation.environment import training_environemnt
    env = training_environemnt()
    return {"layers": len(to_layers(env.reset()[0])), "choices": env.choices}

# Whether the run was trained on this version of the game. Other ones can't play it.
def fits_game(run):
    return run["settings"] == game_settings()

# Every saved run as (path, run), best first. Runs that have not been tested come last, after them those that don't fit the game.
def ranked_runs(folder=MODELS):
    runs = []
    for path in folder.glob("*.pt"):
        try:
            runs.append((path, read_run(path)))
        except Exception as error:
            print(f"Skipping {path.name}, which can't be read: {error}")
    # All runs are ranked on random levels, also the ones that trained on something else
    return sorted(runs, key=lambda item: (fits_game(item[1]), item[1]["scores"].get(RANDOM_LEVEL, (-1, 0))), reverse=True)

def write_leaderboard(folder=MODELS):
    lines = [
        "Best model first, ranked by the share of random test levels it won.",
        "",
        f"{'rank':<6}{'model':<12}{'random':>8}{'reward':>8}{'level_1':>9}{'steps':>12}  {'trained on':<12}last trained"
    ]
    for rank, (path, run) in enumerate(ranked_runs(folder), 1):
        if not fits_game(run):
            lines.append(f"{'-':<6}{path.stem:<12}{'made for an older version of the game':<37}{run['steps'] or '?':>12}  {run['level']:<12}"
                         f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(run['saved']))}")
            continue
        wins, reward = run["scores"].get(RANDOM_LEVEL, (None, None))
        level_1 = run["scores"].get("level_1", (None, None))[0]
        lines.append(
            f"{rank if wins is not None else '-':<6}{path.stem:<12}"
            f"{'untested' if wins is None else f'{wins:.0%}':>8}{'-' if reward is None else f'{reward:.2f}':>8}"
            f"{'-' if level_1 is None else f'{level_1:.0%}':>9}{run['steps'] or '?':>12}  {run['level']:<12}"
            f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(run['saved']))}"
        )
    # Named after this process, because runs that train side by side all write the leaderboard
    temporary = folder / f"{LEADERBOARD}.{os.getpid()}.tmp"
    temporary.write_text("\n".join(lines) + "\n", encoding="utf-8")
    replace_file(temporary, folder / LEADERBOARD)

# run_001, run_002 and so on
def new_run_path(folder=MODELS):
    numbers = [int(path.stem[4:]) for path in folder.glob("run_*.pt") if path.stem[4:].isdigit()]
    return folder / f"run_{max(numbers, default=0) + 1:03}.pt"

# Finds a run by name, such as run_001
def find_run(name, folder=MODELS):
    path = folder / f"{name.removesuffix('.pt')}.pt"
    if not path.exists():
        names = ", ".join(sorted(path.stem for path in folder.glob("*.pt"))) or "none yet"
        raise SystemExit(f"There is no model called {name}. Saved models: {names}")
    return path

# The run that was trained most recently
def latest_run(folder=MODELS):
    runs = ranked_runs(folder)
    if not runs:
        raise SystemExit("There is no saved model to resume. Start one with: python ppo.py")
    return max(runs, key=lambda item: item[1]["saved"])[0]

# The best model of a run, ready to play
def load_model(run):
    model = PlantModel(**run["settings"])
    model.load_state_dict(run["weights"])
    return model.eval()
