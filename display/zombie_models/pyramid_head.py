"""Pyramid-Head Zombie: a heavy stone pyramid on his head."""
from display.zombie_models.shared import dressed, eyes, inner, polygon

def pyramid(canvas, look):
    polygon(canvas, "#D9BE86", (44, 82), (152, 82), (98, 2))
    polygon(canvas, "#BF9F62", (112, 82), (152, 82), (98, 2))
    for y, left, right in ((62, 58, 138), (42, 72, 124), (22, 86, 110)):
        inner(canvas, (left, y), (right, y), width=3)
    eyes(canvas, 64)

def draw(canvas, look):
    dressed(canvas, look, on_head=pyramid)
