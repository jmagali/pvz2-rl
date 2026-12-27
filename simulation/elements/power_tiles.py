"""Power tiles. In Far Future, plant food for a plant on one of these also goes to all plants on tiles with the same symbol."""
from simulation.elements.shared import free_tiles, pick
from simulation.pieces import Tile

SYMBOLS = "cross", "triangle", "square", "plus"
# The one that Tile Turnip makes
TURNIP = "circle"
# How many different symbols a level has and how many tiles each symbol has, and in how many real levels
KINDS = {1: 6, 2: 9, 3: 10, 4: 7}
TILES_EACH = {2: 53, 3: 24, 4: 5}
# They can be in the first columns, up to this one. The wiki doesn't say where they are, so this is a guess.
COLUMNS = 7

def make(rng, level, rows, cols, zombie_types):
    symbols = [str(symbol) for symbol in rng.choice(SYMBOLS, pick(rng, KINDS), replace=False)]
    symbols = [symbol for symbol in symbols for _ in range(pick(rng, TILES_EACH))]
    level["power_tiles"] = [[symbol, row, col] for symbol, (row, col) in zip(symbols, free_tiles(rng, level, len(symbols), rows, 0, COLUMNS))]

def start(game):
    for symbol, row, col in game.level["power_tiles"]:
        game.tiles[row, col] = Tile(symbol, row, col)

def fed(game, plant):
    symbol = game.tile_kind(plant.row, plant.col)
    # The water covers them
    if symbol not in (*SYMBOLS, TURNIP) or game.is_wet(plant.col):
        return
    for (row, col), tile in list(game.tiles.items()):
        if tile.kind == symbol and (row, col) != (plant.row, plant.col) and not game.is_wet(col):
            for other in game.hungry(row, col):
                game.give_food(other)

RULES = {"make": make, "start": start, "fed": fed}
