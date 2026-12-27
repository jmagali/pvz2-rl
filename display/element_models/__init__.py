"""How the special things of each world and special levels look, in one file for each with the same name as in simulation/elements
or simulation/challenges.

A file can have:

    TILES = {...}       How its tiles look, as {kind of the tile: function(canvas)}. The canvas is 200 x 200, and covers a whole tile.
    MESSAGE = "..."     What the window announces when its ambush comes.
    ABOUT = "..."       What the plant chooser says about levels that have it.
    NAME = "..."        For special levels: what the window announces at the start.
    LOST = "..."        For special levels: what it says when the level was lost because of it.
    status(game)        For special levels: a short text for next to the progress bar, such as "Plants 7/15".
    EFFECTS = {...}     What Game.show can show for it, as {name: function(screen, box, size, strength)}. See EFFECTS in renderer.py.
    draw(screen, game, size, progress, left)        Draws something below the zombies. "left" is where the lawn starts.
    draw_over(screen, game, size, progress, left)   The same, but over them.
"""
from importlib import import_module
from pathlib import Path

ELEMENT_MODELS = {
    path.stem: import_module(f"display.element_models.{path.stem}")
    for path in sorted(Path(__file__).parent.glob("*.py")) if path.stem not in ("__init__", "shared")
}

def gathered(name):
    return {key: value for model in ELEMENT_MODELS.values() for key, value in getattr(model, name, {}).items()}

TILE_MODELS = gathered("TILES")
ELEMENT_EFFECTS = gathered("EFFECTS")
