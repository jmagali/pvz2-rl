"""The barrel that a Barrel Roller Zombie pushes. Its planks turn while it rolls."""
from display.zombie_models.shared import BLACK, METAL_DARK, WOOD, circle, inner, rect

def draw(canvas, look):
    rect(canvas, WOOD, (28, 64, 144, 122), 34)
    turn = round(20 * look.pose / 16)
    for y in range(66 + turn, 186, 20):
        inner(canvas, (34, y), (166, y), width=3)
    for x in (44, 140):
        rect(canvas, METAL_DARK, (x, 62, 16, 126), 5)
    circle(canvas, "#F4F0E2", (100, 122), 22)
    rect(canvas, "#F4F0E2", (88, 136, 24, 18), 4)
    for x in (91, 109):
        circle(canvas, BLACK, (x, 122), 6)
