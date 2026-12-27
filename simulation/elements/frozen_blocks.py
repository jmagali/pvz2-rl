"""Frozen blocks. In some levels of Frostbite Caves, plants or zombies are stuck in ice from the start. Whoever breaks the ice sets
them free."""
from simulation.elements.shared import free_tiles, pick
from simulation.pieces import FrozenZombie, Ice

# Of the 16 real levels that have them, this many have plants, zombies and both
WITH = {"plants": 12, "zombies": 2, "both": 2}
# What is in them, how many of it, and in how many levels. A level has one or two kinds of plants.
PLANTS = {
    "wallnut": 4, "sunflower": 3, "twinsunflower": 2, "cabbagepult": 2, "splitpea": 2, "chardguard": 1, "guacodile": 1, "sunshroom": 1,
    "bonkchoy": 1, "spikerock": 1, "fumeshroom": 1, "repeater": 1
}
ZOMBIES = {"conehead": 1, "basic": 1, "blockhead": 1, "yeti_imp": 1, "weasel_hoarder": 1}
NUMBER = 2, 3
# Plants are in the first of these columns and zombies in the last ones. The wiki doesn't say where, so this is a guess.
PLANT_COLUMNS = 0, 5
ZOMBIE_COLUMNS = 5, 9

def make(rng, level, rows, cols, zombie_types):
    what, blocks = pick(rng, WITH), []
    for kind, chances, columns in (("plants", PLANTS, PLANT_COLUMNS), ("zombies", ZOMBIES, ZOMBIE_COLUMNS)):
        if what in (kind, "both"):
            chances = {name: share for name, share in chances.items() if kind == "plants" or name in zombie_types}
            for _ in range(int(rng.integers(1, 3)) if kind == "plants" else 1):
                name = pick(rng, chances)
                blocks += [[name, row, col] for row, col in free_tiles(rng, level, int(rng.integers(NUMBER[0], NUMBER[1] + 1)), rows, *columns)]
    level["frozen_blocks"] = blocks

def start(game):
    for name, row, col in game.level["frozen_blocks"]:
        if name in game.zombie_types:
            game.graves[row, col] = FrozenZombie(row, col, zombie=name)
        else:
            game.put(row, col, game.plant_names.index(name))
            game.ice[row, col] = Ice(row, col)

RULES = {"make": make, "start": start}
