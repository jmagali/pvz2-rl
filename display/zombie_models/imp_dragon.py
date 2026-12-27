"""Imp Dragon Zombie: a small zombie in a dragon costume, which fire can't hurt."""
from display.zombie_models.shared import GOLD, ellipse, imp, polygon, small

def hood(canvas, look):
    polygon(canvas, "#D8362A", (62, 72), (62, 34), (98, 16), (134, 34), (138, 76), (126, 80), (124, 42), (74, 42), (72, 72))
    for x in (76, 98, 120):
        polygon(canvas, GOLD, (x - 9, 26), (x + 9, 26), (x + 3, 2))

def belly(canvas, look):
    ellipse(canvas, "#F2C24B", (74, 92, 38, 50))

def draw(canvas, look):
    def tail(whole, look):
        polygon(whole, "#D8362A", (112, 116), (120, 146), (186, 160), (168, 128))
    small(canvas, tail, look)
    imp(canvas, look, suit="#D8362A", trousers="#D8362A", dress=belly, hat=hood)
