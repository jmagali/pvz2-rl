"""Gargantuar Prime: a huge robot with red laser eyes."""
from display.zombie_models.shared import METAL, METAL_DARK, circle, ellipse, gargantuar, rect

SIZE = 1.5

def armour(canvas, look):
    rect(canvas, "#C4413A", (58, 74, 88, 34), 12)
    circle(canvas, "#56E0EE", (100, 126), 13)
    for x in (56, 146):
        circle(canvas, METAL, (x, 72), 19)

def visor(canvas, look):
    rect(canvas, METAL, (58, 20, 56, 24), 9)
    for x in (74, 94):
        circle(canvas, "#FF4B3A", (x, 50), 6)

def fist(canvas, lifted):
    x, y = (34, 42) if lifted else (32, 126)
    rect(canvas, METAL_DARK, (x - 24, y - 20, 48, 44), 12)

def draw(canvas, look):
    gargantuar(canvas, look, dress=armour, hat=visor, weapon=fist, back=lambda canvas, look: ellipse(canvas, "#3FAE4B", (40, 40, 110, 80)))
