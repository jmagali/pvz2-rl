"""The special things of each world, such as storms, planks and minecarts. Every one has a file of its own, found by its name.

Which world has it, and in how many of its levels, is in "elements" in attributes/worlds.json. A level that has it has a key
with its name, such as level["planks"]. The file has RULES = {moment: function}, with these moments:

    make(rng, level, rows, cols, zombie_types)  A random level is made, and this one has it. Has to fill in level[name].
    start(game)                         The level is set up. Here it can put tiles into game.tiles.
    tick(game)                          Every tick, after the zombies have moved.
    placed(game, plant)                 A plant was just planted.
    fed(game, plant)                    Somebody gave this plant plant food.
    grave(game, grave)                  A new grave came up, or was there from the start.
    arrive(game, zombie, spawn)         A zombie of its ambush just came. See make_ambushes in shared.py.
    pending(game)                       Returns True while the level can't be won yet, because more zombies will come out of it.

An element that is only an ambush doesn't have to do anything but make and arrive. The functions use the methods of Game without
an underscore, and must not import game.py. How it looks is in the file with the same name in display/element_models.

Water, cold winds, graves and jams are older, and are in game.py itself.
"""
from importlib import import_module
from pathlib import Path

MOMENTS = (
    "make", "start", "tick", "placed", "fed", "grave", "arrive", "pending",
    # These are only for simulation/challenges, which explains them
    "title", "share", "excludes", "allows", "ready", "died", "lost", "unmet", "numbers"
)

# The rules of all files in a folder, by name
def load_rules(folder, package):
    found = {}
    for path in sorted(folder.glob("*.py")):
        if path.stem not in ("__init__", "shared"):
            rules = import_module(f"{package}.{path.stem}").RULES
            # A typing mistake would otherwise go unnoticed, because the rule would simply never be used
            if not set(rules) <= set(MOMENTS):
                raise ValueError(f"The rules of {path.stem} have an unknown moment")
            found[path.stem] = dict.fromkeys(MOMENTS) | rules
    return found

ELEMENTS = load_rules(Path(__file__).parent, "simulation.elements")
