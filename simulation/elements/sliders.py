"""Slider tiles. In Frostbite Caves, these blocks of ice float on the lawn, and send every zombie that steps on them to the row above
or below. Zombies in a snowstorm and those that fly pass over them."""
from simulation.elements.shared import free_tiles, pick
from simulation.pieces import Tile

# How many there are, and in how many real levels
SLIDERS = {2: 14, 3: 3, 4: 10, 6: 2}
# In this many of the levels, all of them point the same way. In the others they are split evenly.
SAME_WAY = 11 / 29
# They are in these columns. The wiki doesn't say where, so this is a guess.
COLUMNS = 3, 9
# How far into a tile a zombie gets before it slides, in cells
EDGE = 0.5

def make(rng, level, rows, cols, zombie_types):
    number = pick(rng, SLIDERS)
    ways = [str(rng.choice(("up", "down")))] * number if rng.random() < SAME_WAY else ["up", "down"] * number
    level["sliders"], before = [], list(level.get("taken", []))
    for row, col in free_tiles(rng, level, rows * cols, rows, *COLUMNS):
        way = ways[len(level["sliders"])]
        # They never point off the lawn, and there is never another one right above or below
        goal = row + (-1 if way == "up" else 1)
        if 0 <= goal < rows and not any(other[2] == col and abs(other[1] - row) == 1 for other in level["sliders"]):
            level["sliders"].append([way, row, col])
        if len(level["sliders"]) == number:
            break
    # The other tiles are still free
    level["taken"] = before + [slider[1:] for slider in level["sliders"]]

def start(game):
    for way, row, col in game.level["sliders"]:
        game.tiles[row, col] = Tile(way, row, col)

def tick(game):
    for zombie in game.zombies:
        if zombie.flying or zombie.flight or zombie.storm is not None or zombie.owner is not None or not 0 <= zombie.x < game.cols:
            continue
        # What it pushes gets there first, and then takes it along
        x = zombie.load[0].x if zombie.load else zombie.x
        way = game.tile_kind(zombie.row, int(x)) if x >= 0 else None
        if way in ("up", "down") and x - int(x) <= EDGE:
            zombie.row += -1 if way == "up" else 1
            zombie.eating = False
            for thing in zombie.load:
                thing.row = zombie.row
            game.show("splash", int(x), zombie.row, 1, 1, 0.4)

RULES = {"make": make, "start": start, "tick": tick}
