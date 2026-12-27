"""Remembers what happened in each finished game: what the AI brought and planted, and what the lawn looked like at the end.

The training games of a run are added to a file next to it, such as run_001_games.jsonl, with one game per line. The games
of the leaderboard test are saved in the .pt file, because they belong to the best model in there. charts.py shows both.
"""
import json
from simulation.challenges import CHALLENGES
from simulation.game import PLAYING, WON

# What can make a level special. A level only has the ones that it mentions.
SPECIAL = ("night", "graves", "water", "wind", *CHALLENGES)

# A finished game as a small dictionary. Plants and zombies go by name, because their numbers change when others are added.
def record_of(game):
    names, cols = game.plant_names, game.cols
    lawn, zombies = {}, {}
    for plant in game.lily_pads + game.plants + game.hot_potatoes:
        # Tiles are counted through row by row, from the top left
        lawn.setdefault(names[plant.type], []).append(plant.row * cols + plant.col)
    for zombie in game.zombies:
        zombies.setdefault(zombie.name, []).append([zombie.row, round(zombie.x, 1)])
    return {
        "won": game.status == WON,
        "cut": game.status == PLAYING,  # It took too long, so it was stopped
        "world": game.world,
        "special": [name for name in SPECIAL if name in game.level],
        "zombies": len(game.spawns),
        "waves": len(game.waves),
        "wave": game.waves_come,        # How many of them had come
        "seconds": round(game.seconds),
        "sun": game.sun,
        "chosen": [names[plant] for plant in game.chosen],
        "planted": {names[plant]: times for plant, times in game.planted.items()},
        "lawn": lawn,                   # What stood there at the end
        "left": zombies                 # The zombies that were still there, as [row, distance from the house]
    }

def games_path(path):
    return path.with_name(f"{path.stem}_games.jsonl")

# A new run starts with an empty file, also if there is one left of a deleted run with the same name
def start_games(path):
    path.parent.mkdir(exist_ok=True)
    games_path(path).write_text("", encoding="utf-8")

def add_games(path, games):
    with open(games_path(path), "a", encoding="utf-8", newline="\n") as file:
        file.writelines(json.dumps(game, separators=(",", ":")) + "\n" for game in games)

# The latest training games of a run, and how many there are in all. Runs from before this file existed have none.
def read_games(path, most):
    if not games_path(path).exists():
        return [], 0
    # What comes after the last line break is still being written
    lines = games_path(path).read_text(encoding="utf-8").split("\n")[:-1]
    return [json.loads(line) for line in lines[-most:]], len(lines)
