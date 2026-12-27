"""Pelican Zombie: hangs from a big pelican that flies very fast."""
from display.zombie_models.shared import circle, dressed, ellipse, eye, polygon

HOVER = 0.18

def draw(canvas, look):
    dressed(canvas, look, arms="up")
    wing = round(18 * look.swing)
    for tip, root in ((2, 82), (198, 118)):
        polygon(canvas, "#C98A5A", (root, 10), (root, 38), (tip, 28 - wing))
    ellipse(canvas, "#D9A06C", (72, 4, 68, 40))
    circle(canvas, "#F3E3CC", (68, 16), 16)
    polygon(canvas, "#F2A53A", (56, 10), (56, 20), (10, 24))
    polygon(canvas, "#E8893A", (56, 20), (14, 25), (44, 46), (58, 36))
    eye(canvas, 66, 13, 6)
