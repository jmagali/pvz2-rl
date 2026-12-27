"""Pirate Captain Zombie: with a big hat, a hook and a parrot on his shoulder. The state says that the parrot is away."""
from display.zombie_models.shared import GOLD, METAL, circle, dressed, ellipse, eye, line, polygon

def coat(canvas, look):
    polygon(canvas, "#2F3F78", (70, 84), (90, 84), (92, 160), (62, 160))
    polygon(canvas, "#2F3F78", (130, 84), (106, 84), (104, 160), (138, 160))
    for y in (98, 114, 130):
        circle(canvas, GOLD, (88, y), 4)

def hat(canvas, look):
    polygon(canvas, "#2B2B2B", (44, 40), (62, 10), (98, 2), (134, 10), (152, 40))
    line(canvas, GOLD, (50, 40), (146, 40), 5)
    circle(canvas, "#F4F0E2", (98, 22), 9)
    polygon(canvas, "#4A3222", (74, 80), (122, 80), (112, 112), (98, 122), (84, 112))

def draw(canvas, look):
    dressed(canvas, look, dress=coat, hat=hat)
    line(canvas, METAL, (34, 102), (18, 92), 7)
    if not look.state:
        ellipse(canvas, "#3FAE4B", (132, 66, 28, 44))
        circle(canvas, "#D8362A", (142, 64), 14)
        polygon(canvas, "#F2A53A", (130, 60), (130, 72), (120, 70))
        eye(canvas, 140, 62, 5)
