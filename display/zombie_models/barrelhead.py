"""Barrelhead Zombie: a barrel over his head."""
from display.zombie_models.shared import METAL_DARK, WOOD, dressed, eyes, inner, rect

def barrel(canvas, look):
    rect(canvas, WOOD, (54, 6, 90, 88), 16)
    for x in (76, 98, 122):
        inner(canvas, (x, 10), (x, 90), width=3)
    for y in (14, 76):
        rect(canvas, METAL_DARK, (52, y, 94, 9), 3)
    eyes(canvas, 50)

def draw(canvas, look):
    dressed(canvas, look, on_head=barrel)
