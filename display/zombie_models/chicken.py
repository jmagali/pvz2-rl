"""Zombie Chicken: small and very fast."""
from display.zombie_models.shared import circle, ellipse, eye, line, polygon

SIZE = 0.55

def draw(canvas, look):
    step = round(18 * look.swing)
    for x, move in ((92, step), (114, -step)):
        line(canvas, "#F2A53A", (x, 146), (x - move, 182), 9)
    polygon(canvas, "#F6F2E4", (140, 110), (186, 72), (180, 124))
    ellipse(canvas, "#F6F2E4", (48, 84, 118, 76))
    circle(canvas, "#F6F2E4", (62, 74), 32)
    for x, y in ((46, 42), (62, 34), (78, 42)):
        circle(canvas, "#D8362A", (x, y), 11)
    polygon(canvas, "#F2A53A", (36, 68), (36, 90), (8, 82))
    eye(canvas, 56, 70, 11)
