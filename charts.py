"""Draws the .csv files of the runs in models/ as one web page, to follow a run and to compare several.

It also shows which plants the AI brought and planted, and what happened in each game. See learning/games.py.

The page needs no internet and nothing installed. Its layout and code are in display/charts_template.html, and
this file only fills in the numbers.
"""
import argparse
import csv
import io
import json
import math
import time
import webbrowser
from pathlib import Path
from simulation.challenges import CHALLENGES
from simulation.game import RANDOM_LEVEL, load_attributes
from ppo import MAX_KL, PICK_SEEDS
from learning.games import games_path, read_games
from learning.runs import HISTORY, MODELS, fits_game, read_run, replace_file

TEMPLATE = Path(__file__).parent / "display" / "charts_template.html"
PAGE = "charts.html"
# Different looks for a line: 8 colours, each with 3 kinds of dashes and dots. Must match the template.
LOOKS = 24
# A run plays thousands of training games. The page only gets the latest of them, or it would become slow to open.
TRAINING_GAMES = 2000
# With --watch: how often the files are read again, and how often the page loads itself again
WATCH_SECONDS = 10
RELOAD_SECONDS = 20

# Training rewrites the file while we may be reading it, so wait a moment if the last line isn't finished
def read_text(path):
    for _ in range(5):
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        if text.endswith("\n"):
            break
        time.sleep(0.2)
    return text[:text.rfind("\n") + 1]

# None for everything that isn't a normal number: missing, empty or nan, such as the wins before any game has ended
def to_number(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None

# One list per column, without rows that have no usable step number
def to_columns(rows):
    columns = {name: [] for name in HISTORY}
    for row in rows:
        numbers = {name: to_number(row.get(name)) for name in HISTORY}
        steps = numbers["steps"]
        if steps is None or (columns["steps"] and steps <= columns["steps"][-1]):
            continue
        for name in HISTORY:
            columns[name].append(numbers[name])
    return columns

def read_history(path):
    try:
        return to_columns(csv.DictReader(io.StringIO(read_text(path))))
    except (OSError, csv.Error) as error:
        print(f"Skipping {path.name}, which can't be read: {error}")
        return to_columns([])

# What the page needs from a .pt file. Reading one is slow, so --watch only reads the ones that changed.
def read_model(path, known):
    try:
        changed = path.stat().st_mtime
        if path not in known or known[path][0] != changed:
            run = read_run(path)
            wins, _ = run["scores"].get(RANDOM_LEVEL, (None, None))
            known[path] = changed, {
                "level": run["level"], "score": wins, "fits": fits_game(run), "planned": run["schedule"][1],
                "test_games": run["test_games"],
                "history": to_columns([dict(zip(HISTORY, row)) for row in run["history"]])
            }
    except Exception:
        # It is being replaced right now, or damaged. Use what we knew before, if anything.
        if path not in known:
            print(f"Can't read {path.name}, so its leaderboard score is left out")
    return known[path][1] if path in known else None

# The latest training games of a run, and how many it played in all. Only reads the file again when it has changed.
def read_training(path, known):
    file = games_path(path)
    try:
        changed = file.stat().st_mtime if file.exists() else None
        if file not in known or known[file][0] != changed:
            known[file] = changed, read_games(path, TRAINING_GAMES)
    except (OSError, ValueError) as error:
        print(f"Can't read {file.name}, so its games are left out: {error}")
    return known[file][1] if file in known else ([], 0)

# A run keeps its look when others are added, deleted or hidden, because it comes from the number in its name
def choose_looks(names):
    looks = {}
    # Other names go last, because they have no look of their own and could take one that belongs to a number
    for name in sorted(names, key=lambda name: not name.removeprefix("run_").isdecimal()):
        number = name.removeprefix("run_")
        look = int(number) - 1 if number.isdecimal() else 0
        # Take the next free one if another run has it. After 24 runs, looks have to repeat.
        while len(looks) < LOOKS and look % LOOKS in looks.values():
            look += 1
        looks[name] = look % LOOKS
    return looks

def read_folder(folder, known):
    names = sorted({path.stem for kind in ("*.csv", "*.pt") for path in folder.glob(kind)})
    looks = choose_looks(names)
    runs = []
    for name in names:
        table, model_path = folder / f"{name}.csv", folder / f"{name}.pt"
        model = read_model(model_path, known) if model_path.exists() else None
        history = read_history(table) if table.exists() else to_columns([])
        if model and not history["steps"]:
            # The .pt file remembers the same numbers
            history = model["history"]
        training, played = read_training(model_path, known)
        runs.append({"name": name, "look": looks[name], "history": history, "training_games": training, "played": played,
                     "test_games": model["test_games"] if model else []} |
                    {key: model[key] if model else None for key in ("level", "score", "fits", "planned")})
    return runs

def write_page(folder, runs, chosen, watching):
    data = {
        "runs": runs, "chosen": chosen, "reload": RELOAD_SECONDS if watching else 0, "folder": str(folder),
        "written": time.strftime("%Y-%m-%d %H:%M:%S"), "levels": len(PICK_SEEDS), "max_kl": MAX_KL,
        "plants": {name: stats["display_name"] for name, stats in load_attributes("plants").items()},
        "worlds": {name: stats["display_name"] for name, stats in load_attributes("worlds").items()},
        "challenges": {name: rules["title"] for name, rules in CHALLENGES.items()}
    }
    # "</script>" inside a name would end the script early
    text = json.dumps(data, allow_nan=False, separators=(",", ":")).replace("<", "\\u003c")
    path = folder / PAGE
    temporary = folder / f"{PAGE}.tmp"
    temporary.write_text(TEMPLATE.read_text(encoding="utf-8").replace("/*DATA*/null", text), encoding="utf-8")
    replace_file(temporary, path)
    return path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Show how the training runs developed, as a page in the browser.")
    parser.add_argument("names", nargs="*", metavar="RUN", help="runs to start with, such as run_001 run_002 (default: all). The others can be switched on in the page.")
    parser.add_argument("--folder", type=Path, default=MODELS, help="where the runs are (default: models). The page is written there too.")
    parser.add_argument("--no-open", action="store_true", help="only write the page, without opening the browser")
    parser.add_argument("--watch", action="store_true", help="keep the page up to date while training is going on, until you press Ctrl+C")
    args = parser.parse_args()
    
    folder = args.folder.resolve()
    known = {}
    runs = read_folder(folder, known)
    if not runs:
        raise SystemExit(f"There are no runs in {folder}. Start one with: python ppo.py")
    chosen = [name.removesuffix(".csv").removesuffix(".pt") for name in args.names]
    for name in chosen:
        if name not in [run["name"] for run in runs]:
            raise SystemExit(f"There is no run called {name}. Runs: {', '.join(run['name'] for run in runs)}")
    
    path = write_page(folder, runs, chosen, args.watch)
    print(f"Saved {path}")
    if not args.no_open:
        webbrowser.open(path.as_uri())
    if args.watch:
        print("Keeping it up to date. Press Ctrl+C to stop.", flush=True)
        try:
            while True:
                time.sleep(WATCH_SECONDS)
                latest = read_folder(folder, known)
                if latest != runs:
                    runs = latest
                    write_page(folder, runs, chosen, True)
        except KeyboardInterrupt:
            # Without this the page would keep loading itself again
            write_page(folder, runs, chosen, False)
