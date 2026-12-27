"""Jetpack Zombie: flies with two burning rockets on his back."""
from display.zombie_models.shared import METAL, dressed, polygon, rect

HOVER = 0.22

def draw(canvas, look):
    for x in (124, 146):
        polygon(canvas, "#F2671F", (x, 138), (x + 18, 138), (x + 9, 164 + round(10 * look.swing)))
        rect(canvas, METAL, (x, 86, 18, 54), 8)
        polygon(canvas, "#C4413A", (x, 90), (x + 18, 90), (x + 9, 72))
    dressed(canvas, look)
