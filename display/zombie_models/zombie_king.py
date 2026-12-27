"""Zombie King: sits on his throne with a crown and a red cloak."""
from display.zombie_models.shared import GOLD, WOOD, circle, dressed, line, polygon, rect

SIZE = 1.15

def crown(canvas, look):
    polygon(canvas, GOLD, (64, 34), (60, 2), (80, 18), (98, 0), (116, 18), (136, 2), (132, 34))
    for x in (78, 98, 118):
        circle(canvas, "#C4413A", (x, 28), 5)

def cloak(canvas, look):
    polygon(canvas, "#C4413A", (74, 84), (126, 84), (146, 160), (54, 160))
    rect(canvas, "#F4F0E2", (70, 82, 58, 13), 6)
    line(canvas, "#F4F0E2", (56, 158), (144, 158), 10)

def draw(canvas, look):
    rect(canvas, "#5B3A86", (56, 24, 98, 156), 14)
    rect(canvas, WOOD, (48, 128, 114, 54), 8)
    for x in (58, 152):
        circle(canvas, GOLD, (x, 26), 11)
    dressed(canvas, look, dress=cloak, hat=crown, legs=False)
    line(canvas, GOLD, (32, 134), (32, 70), 8)
    circle(canvas, "#C4413A", (32, 64), 12)
