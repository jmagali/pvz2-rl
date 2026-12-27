"""Weasel Hoarder: carries a hollow log full of weasels on her head. The state says that it broke."""
from display.zombie_models.shared import BLACK, WOOD, circle, dressed, inner, polygon, rect

def log(canvas, look):
    polygon(canvas, "#C9782F", (62, 62), (66, 28), (98, 18), (130, 28), (144, 92), (124, 80), (122, 40), (76, 40))
    if look.state:
        return
    rect(canvas, WOOD, (38, 0, 122, 38), 16)
    circle(canvas, "#3B2A1C", (54, 19), 15)
    circle(canvas, "#F4FAFF", (52, 21), 9)
    circle(canvas, BLACK, (49, 19), 3)
    inner(canvas, (84, 12), (148, 12), width=3)
    inner(canvas, (92, 26), (142, 26), width=3)

def draw(canvas, look):
    dressed(canvas, look, hat=log)
