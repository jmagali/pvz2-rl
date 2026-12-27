"""Mummified Gargantuar: wrapped in bandages, and hits with a stone pillar."""
from display.zombie_models.shared import gargantuar, imp, inner, pole, rect

SIZE = 1.45

def bandages(canvas, look):
    for y in (74, 94, 114, 134):
        inner(canvas, (46, y + 10), (158, y - 8), width=3)

def cloth(canvas, look):
    inner(canvas, (62, 38), (110, 30), width=3)
    inner(canvas, (64, 30), (106, 24), width=3)

def pillar(canvas, lifted):
    pole(canvas, lifted, "#D9BE86", 26, lambda canvas, end: rect(canvas, "#BF9F62", (end[0] - 21, end[1] - 10, 42, 22), 4))

def draw(canvas, look):
    gargantuar(canvas, look, dress=bandages, hat=cloth, weapon=pillar, back=imp)
