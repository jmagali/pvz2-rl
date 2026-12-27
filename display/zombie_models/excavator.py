"""Excavator Zombie: holds a big shovel in front of him, until a magnet takes it."""
from display.zombie_models.shared import METAL, WOOD, circle, dressed, ellipse, eyes, inner, line, polygon, rect

def helmet(canvas, look):
    ellipse(canvas, "#F2C230", (58, 14, 80, 44))
    rect(canvas, "#F2C230", (48, 34, 92, 10), 5)
    circle(canvas, "#FFF2A8", (76, 26), 9)
    eyes(canvas)

def draw(canvas, look):
    dressed(canvas, look, hat=helmet)
    if not look.state:
        line(canvas, WOOD, (40, 132), (30, 74), 10)
        polygon(canvas, METAL, (6, 70), (54, 62), (50, 22), (28, 2), (6, 26))
        inner(canvas, (29, 60), (28, 24), width=3)
