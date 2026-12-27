"""Tomb Raiser Zombie: carries a sack of bones on his back."""
from display.zombie_models.shared import circle, dressed, ellipse, line, polygon, thrown

def bone(canvas, start=(30, 70), end=(46, 128), width=9):
    line(canvas, "#F4F0E2", start, end, width)
    for x, y in (start, end):
        for side in (-1, 1):
            circle(canvas, "#F4F0E2", (x + side * width * 0.7, y), width * 0.75)

def sack(canvas, look):
    ellipse(canvas, "#9A7445", (104, 66, 62, 78))
    for start, end in (((122, 70), (116, 40)), ((142, 70), (152, 42))):
        bone(canvas, start, end, 7)

def mask(canvas, look):
    polygon(canvas, "#4A3E66", (62, 48), (72, 24), (98, 18), (126, 26), (134, 50))

def draw(canvas, look):
    sack(canvas, look)
    dressed(canvas, look, hat=mask)
    bone(canvas)

EFFECTS = {"bone": thrown(lambda canvas: bone(canvas, (50, 60), (150, 140), 24))}
