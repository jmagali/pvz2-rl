"""Gold tiles. In Lost City, a plant on one gives 50 sun right away and again every 20 seconds. Imp Porters set up their tents on
them. They are the same tiles that Gold Leaf makes."""
from simulation.elements.shared import free_tiles

# How many there are in the real levels
NUMBERS = 6, 5, 5, 13, 5, 5, 6, 8, 5, 13, 10, 7, 8, 4, 3, 10, 5, 13, 10, 6, 5, 3, 7
# The columns they are in. The wiki only says that those of later levels are "close to the right side", so this is a guess.
COLUMNS = 1, 8

def make(rng, level, rows, cols, zombie_types):
    tiles = free_tiles(rng, level, int(rng.choice(NUMBERS)), rows, *COLUMNS)
    level["gold_tiles"] = [list(tile) for tile in tiles]

def start(game):
    for row, col in game.level["gold_tiles"]:
        game.cover("gold", row, col, game.plant_names.index("goldleaf"))

RULES = {"make": make, "start": start}
