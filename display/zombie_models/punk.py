"""Punk Zombie: a leather jacket, spikes and a green mohawk."""
from display.zombie_models.shared import METAL, circle, dressed, line, polygon

def jacket(canvas, look):
    polygon(canvas, "#2B2B33", (72, 84), (92, 84), (94, 148), (72, 148))
    polygon(canvas, "#2B2B33", (128, 84), (106, 84), (104, 148), (128, 148))
    for x in (76, 120):
        circle(canvas, METAL, (x, 92), 5)

def mohawk(canvas, look):
    for x, tip in ((72, 58), (86, 80), (100, 102), (114, 126)):
        polygon(canvas, "#7BE04A", (x - 9, 32), (x + 11, 28), (tip, 0))
    line(canvas, METAL, (72, 84), (124, 84), 6)
    circle(canvas, METAL, (70, 74), 5)

def draw(canvas, look):
    dressed(canvas, look, suit="#C4413A", trousers="#33384A", dress=jacket, hat=mohawk)
