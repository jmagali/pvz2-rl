"""8-Bit Conehead Zombie: a zombie out of big pixels with a cone."""
from display.zombie_models.shared import TINTS

PIXELS = """
....c....
...ccc...
..ccccc..
.hsssssh.
.swbswbs.
.sssssss.
...ttt...
sssttttt.
...ttttt.
...ppppp.
...pp.pp.
...pp.pp.
"""
COLOURS = {"h": "#5A3A22", "s": "#9CD08A", "w": "#FFFFFF", "b": "#111111", "t": "#3FC3D6", "p": "#7A3FA8", "c": "#F07A1A"}
SIZE_OF_PIXEL = 15

def draw(canvas, look):
    rows = PIXELS.split()
    colours = COLOURS | (dict(zip("stp", TINTS[look.tint])) if look.tint else {})
    for y, row in enumerate(rows):
        # It walks by lifting one foot, like in an old game
        lifted = look.pose % 8 < 4 and y == len(rows) - 1
        for x, pixel in enumerate(row):
            if pixel != "." and not (lifted and x > 4):
                canvas.fill(colours[pixel], (32 + SIZE_OF_PIXEL * x, 4 + SIZE_OF_PIXEL * y, SIZE_OF_PIXEL, SIZE_OF_PIXEL))
