"""Brickhead Zombie: a small wall of bricks on his head."""
from display.zombie_models.shared import dressed, eyes, inner, rect

def bricks(canvas, look):
    rect(canvas, "#B5533C", (54, 2, 92, 84), 4)
    for y in (22, 43, 65):
        inner(canvas, (56, y), (144, y), width=3)
    for y, places in ((4, (84, 116)), (23, (70, 100, 130)), (66, (70, 100, 130))):
        for x in places:
            inner(canvas, (x, y), (x, y + 18), width=3)
    eyes(canvas, 54)

def draw(canvas, look):
    dressed(canvas, look, on_head=bricks)
