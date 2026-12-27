"""Imp Mermaid Zombie: a small zombie with a fish tail and shells."""
from display.zombie_models.shared import circle, imp, polygon

def tail(canvas, look):
    polygon(canvas, "#3FB59A", (74, 126), (126, 126), (112, 176), (88, 176))
    for x in (86, 112):
        circle(canvas, "#F48FBF", (x, 102), 11)

def hair(canvas, look):
    polygon(canvas, "#D8462A", (62, 70), (66, 26), (98, 14), (132, 26), (146, 100), (124, 88), (122, 40), (76, 38))
    circle(canvas, "#FFE48A", (120, 28), 8)

def draw(canvas, look):
    imp(canvas, look._replace(variant=0), trousers="#3FB59A", dress=tail, hat=hair)
