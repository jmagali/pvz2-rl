"""How the zombies look. Every zombie has a file with its name in here, which is found by itself.

The file of a zombie has a function draw(canvas, look) that draws it on a canvas of 200 x 200, facing left. "look" is a Look
from shared.py. The black outline is added afterwards. A file can also have:

    SIZE = 1.5          How big the canvas is on the lawn, in cells. Without this, it is 1.
    HOVER = 0.3         How high it floats above the ground while it flies, in cells.
    BLOCKS = {...}      What it puts on plants, as {kind of the block: function(canvas, cracks)}. Cracks go from 0 to 5.
    SPELLS = {...}      What plants look like under its spell, as {"enchanted" or "lulled": function(canvas)}.
    EFFECTS = {...}     What Game.show can show for it, as {name: function(screen, box, size, strength)}. See EFFECTS in renderer.py.

A zombie without a file looks like a plain one. The ordinary zombies of a world wear the clothes from the file of that world
in the folder clothes, which can have:

    SUIT, TROUSERS, SKIN = "#6B4A35", ...
    dress(canvas, look)     Draws something over the suit, such as a tie.
    hat(canvas, look)       What plain zombies wear on their head.
    cone(canvas), bucket(canvas)    Instead of the ordinary cone and bucket.
    flag(canvas, x, y)      What is on the flag, instead of a brain. The middle of the cloth is at (x, y).
"""
from importlib import import_module
from pathlib import Path

ZOMBIE_MODELS = {
    path.stem: import_module(f"display.zombie_models.{path.stem}")
    for path in sorted(Path(__file__).parent.glob("*.py")) if path.stem not in ("__init__", "shared")
}

def gathered(name):
    return {key: value for model in ZOMBIE_MODELS.values() for key, value in getattr(model, name, {}).items()}

BLOCK_MODELS = gathered("BLOCKS")
SPELL_MODELS = gathered("SPELLS")
ZOMBIE_EFFECTS = gathered("EFFECTS")
