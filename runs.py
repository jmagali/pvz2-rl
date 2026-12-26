"""Saves training runs in the models folder, one file per run, and ranks them in models/leaderboard.txt."""
import os
import time
from pathlib import Path
import torch
from game import RANDOM_LEVEL
from model import PlantModel

MODELS = Path(__file__).parent / "models"
LEADERBOARD = "leaderboard.txt"

# A run is a dictionary with:
#   settings   shape of the network
#   weights    the best model so far, which is the one that plays
#   scores     how that model did on the test levels: {level: (share won, average reward)}
#   latest     the weights where training stopped, which is where it continues from
#   optimizer  what the optimizer remembers, or None
#   level      the level it trains on
#   steps      steps trained in total
#   schedule   (first step, last step) of the current stretch of training
#   saved      when it was last trained, in seconds since 1970
def read_run(path):
    run = torch.load(path, weights_only=True)
    # Models saved before runs existed only have settings and weights
    older = {
        "scores": {}, "latest": run["weights"], "optimizer": None, "level": RANDOM_LEVEL,
        "steps": 0, "schedule": (0, 0), "saved": path.stat().st_mtime
    }
    return older | run

# Writes to a temporary file first, so stopping halfway cannot damage a saved run
def save_run(path, run):
    path.parent.mkdir(exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    torch.save(run, temporary)
    os.replace(temporary, path)
    write_leaderboard(path.parent)

# Every saved run as (path, run), best first. Runs that have not been tested come last.
def ranked_runs(folder=MODELS):
    runs = []
    for path in folder.glob("*.pt"):
        try:
            runs.append((path, read_run(path)))
        except Exception as error:
            print(f"Skipping {path.name}, which can't be read: {error}")
    # All runs are ranked on random levels, also the ones that trained on something else
    return sorted(runs, key=lambda item: item[1]["scores"].get(RANDOM_LEVEL, (-1, 0)), reverse=True)

def write_leaderboard(folder=MODELS):
    lines = [
        "Best model first, ranked by the share of random test levels it won.",
        "",
        f"{'rank':<6}{'model':<12}{'random':>8}{'reward':>8}{'level_1':>9}{'steps':>12}  {'trained on':<12}last trained"
    ]
    for rank, (path, run) in enumerate(ranked_runs(folder), 1):
        wins, reward = run["scores"].get(RANDOM_LEVEL, (None, None))
        level_1 = run["scores"].get("level_1", (None, None))[0]
        lines.append(
            f"{rank if wins is not None else '-':<6}{path.stem:<12}"
            f"{'untested' if wins is None else f'{wins:.0%}':>8}{'-' if reward is None else f'{reward:.2f}':>8}"
            f"{'-' if level_1 is None else f'{level_1:.0%}':>9}{run['steps'] or '?':>12}  {run['level']:<12}"
            f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(run['saved']))}"
        )
    temporary = folder / (LEADERBOARD + ".tmp")
    temporary.write_text("\n".join(lines) + "\n", encoding="utf-8")
    os.replace(temporary, folder / LEADERBOARD)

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
