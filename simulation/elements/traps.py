"""Trap tiles. In a few levels of Lost City, a zombie that steps on one or a plant that is planted on it sets off fire along the row,
or a boulder that rolls down the column. Both get plants and zombies alike."""
from simulation.elements.shared import free_tiles
from simulation.pieces import TICKS_PER_SECOND, Tile, to_ticks

# A level has five of them, two or three of each kind, like days 22 and 28
NUMBERS = 2, 3
# The columns they are in, as a guess
COLUMNS = 3, 9
# What the fire does. The wiki says that it is like a Jalapeno.
FIRE = 1800
# How long a boulder takes for each row, and how long it takes until a trap works again, in seconds. Both are guesses.
ROLL_TIME = 0.2
READY_AGAIN = 15

def make(rng, level, rows, cols, zombie_types):
    kinds = [str(kind) for kind in rng.permutation(("flame", "boulder"))]
    kinds = [kinds[0]] * NUMBERS[0] + [kinds[1]] * NUMBERS[1]
    level["traps"] = [[kind, row, col] for kind, (row, col) in zip(kinds, free_tiles(rng, level, len(kinds), rows, *COLUMNS))]

def start(game):
    for kind, row, col in game.level["traps"]:
        game.tiles[row, col] = Tile(kind, row, col)

# Fire along the whole row, below whatever flies
def burn_row(game, row):
    game.show("green_flames", 0, row, game.cols, 1, 1)
    for zombie in game.zombies_between(row, 0, game.cols):
        if not zombie.flying:
            game.damage(zombie, FIRE, thaws=True)
    for plants in (game.grid[row], game.pads[row]):
        for plant in list(plants):
            if plant is not None:
                game.crush(plant)

# Its own column and the one in front of it. It throws everything off the screen, also what flies.
def roll(game, col):
    cols = [near for near in (col - 1, col) if near >= 0]
    for row in range(game.rows):
        game.show("boulder", cols[0], row, len(cols), 1, ROLL_TIME)
        for zombie in game.zombies_between(row, cols[0], col + 1):
            game.damage(zombie, zombie.health)
            zombie.health = 0
        for near in cols:
            for plant in (game.grid[row][near], game.pads[row][near]):
                if plant is not None:
                    game.crush(plant)
        for _ in range(to_ticks(ROLL_TIME)):
            yield

def set_off(game, tile):
    if game.ticks < tile.ready_at:
        return
    tile.ready_at = game.ticks + READY_AGAIN * TICKS_PER_SECOND
    if tile.kind == "flame":
        burn_row(game, tile.row)
    else:
        game.let_run(roll(game, tile.col))

def tick(game):
    for zombie in list(game.zombies):
        if zombie.flying or zombie.flight or zombie.health <= 0 or not 0 <= zombie.x < game.cols:
            continue
        tile = game.tiles.get((zombie.row, int(zombie.x)))
        if tile is not None and tile.kind in ("flame", "boulder"):
            set_off(game, tile)

def placed(game, plant):
    tile = game.tiles.get((plant.row, plant.col))
    if tile is not None and tile.kind in ("flame", "boulder"):
        set_off(game, tile)

RULES = {"make": make, "start": start, "tick": tick, "placed": placed}
