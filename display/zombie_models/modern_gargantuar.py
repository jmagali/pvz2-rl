"""Gargantuar: in torn clothes, and hits with a telephone pole."""
from display.zombie_models.shared import WOOD, circle, gargantuar, imp, line, pole, polygon, rect

SIZE = 1.45

def patches(canvas, look):
    polygon(canvas, "#E8E2D0", (84, 60), (122, 60), (112, 112), (98, 128), (88, 108))
    rect(canvas, "#8A6A52", (56, 112, 24, 22), 3)
    rect(canvas, "#4A3222", (54, 144, 98, 9))

def telephone_pole(canvas, lifted):
    def end(canvas, place):
        x, y = place
        line(canvas, WOOD, (x - 2, y - 26), (x + 34, y + 8), 11)
        circle(canvas, "#A9D8F2", (x + 32, y - 4), 6)
    pole(canvas, lifted, WOOD, 18, end)

def draw(canvas, look):
    gargantuar(canvas, look, dress=patches, weapon=telephone_pole, back=imp)
