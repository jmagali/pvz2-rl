"""Endangered plants stand on the lawn from the start, and the level is lost when one of them is gone, for whatever reason."""
from simulation.challenges.shared import real_level
from simulation.elements.shared import free_tiles

# The columns they are in, counted from 0. The wiki gives only a few, mostly the fifth column, so this is a guess.
COLUMNS = 2, 5
# Where the planks and the open water of Pirate Seas start
DECK = 5

def make(rng, level, rows, cols, zombie_types):
    plants = [name for name, number in real_level(rng, "endangered", level["world"]).items() for _ in range(number)]
    last = DECK if level["world"] == "pirate_seas" else COLUMNS[1]
    if "water" in level:
        # Always dry
        last = min(last, cols - level["water"]["tide_line"])
    first = min(COLUMNS[0], last - 1)
    level["endangered"] = [[name, row, col] for name, (row, col) in zip(plants, free_tiles(rng, level, len(plants), rows, first, last))]

def start(game):
    game.endangered = [game.put(row, col, game.plant_names.index(name)) for name, row, col in game.level["endangered"]]

def lost(game):
    return any(game.grid[plant.row][plant.col] is not plant for plant in game.endangered)

RULES = {"title": "Save Our Seeds", "share": 26, "make": make, "start": start, "lost": lost}
