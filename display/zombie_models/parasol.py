"""Parasol Zombie: a lady with a big pink parasol above her."""
from display.zombie_models.shared import WOOD, dressed, line, polygon

def hair(canvas, look):
    polygon(canvas, "#8A4A2A", (62, 56), (66, 30), (98, 22), (130, 30), (140, 84), (124, 78), (122, 44), (76, 42))

def dress(canvas, look):
    polygon(canvas, "#D98AB0", (76, 84), (122, 84), (140, 166), (60, 166))
    line(canvas, "#F6F2E4", (72, 126), (128, 126), 7)

def draw(canvas, look):
    line(canvas, WOOD, (40, 112), (74, 12), 6)
    dressed(canvas, look, dress=dress, hat=hair)
    polygon(canvas, "#E8609C", (2, 40), (16, 12), (50, 0), (106, 0), (146, 14), (160, 40), (134, 32), (108, 40), (80, 32), (54, 40), (28, 32))
    for x in (54, 108):
        line(canvas, "#F6F2E4", (x, 34), (78 + (x - 81) * 0.3, 3), 4)
