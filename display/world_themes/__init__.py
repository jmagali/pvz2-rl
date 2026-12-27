"""How the lawn looks in each world, in one file per world with the names from WORLDS in attributes.py.

A file can have the following. What is missing looks like the front yard.

    TILES = "#8DB63A", "#6E9A2C"    The two colours of the tiles.
    STRIP = "#B9A77C"               The strip on the left, where the lawn mowers wait.
    decorate(surface, tile, row, col, chance)   Draws something on this tile, which is a pygame.Rect. "chance" is a
                                                random.Random that gives the same numbers for a tile every time.
    decorate_strip(surface, box)                The same for the strip.
"""
from importlib import import_module
from importlib.util import find_spec

def theme_of(world):
    name = f"display.world_themes.{world}"
    return import_module(name) if world and find_spec(name) else None
