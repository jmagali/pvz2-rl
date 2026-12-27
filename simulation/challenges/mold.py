"""Dave's mold colonies: nothing can be planted on them. Zombies don't care."""
from simulation.elements.shared import pick
from simulation.pieces import Tile

# How many columns they cover, counted from the house, and in how many of the real levels that say so
COLUMNS = {1: 1, 2: 5, 3: 1}

def make(rng, level, rows, cols, zombie_types):
    level["mold"] = [[row, col] for col in range(pick(rng, COLUMNS)) for row in range(rows)]
    level.setdefault("taken", []).extend(level["mold"])

def start(game):
    for row, col in game.level["mold"]:
        game.tiles[row, col] = Tile("mold", row, col)

RULES = {"title": "Mold", "share": 13, "make": make, "start": start}
