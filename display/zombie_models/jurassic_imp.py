"""Jurassic Imp: a small, fast zombie in half of an eggshell."""
from display.zombie_models.shared import circle, imp, polygon

def shell(canvas, look):
    polygon(canvas, "#F4EBD0", (62, 44), (68, 20), (98, 4), (128, 20), (136, 44), (122, 34), (110, 46), (98, 34), (86, 46), (74, 34))
    for x, y in ((84, 22), (110, 18)):
        circle(canvas, "#7BA05A", (x, y), 5)

def leaves(canvas, look):
    for x in range(72, 124, 14):
        polygon(canvas, "#4B7A2E", (x, 132), (x + 16, 132), (x + 8, 160))

def draw(canvas, look):
    imp(canvas, look, dress=leaves, hat=shell)
