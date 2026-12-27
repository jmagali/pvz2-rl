"""Dark Ages Gargantuar: chains around his body, and a wooden beam from a pillory."""
from display.zombie_models.shared import METAL, METAL_DARK, WOOD, circle, gargantuar, imp, line, pole, polygon

SIZE = 1.45

def chains(canvas, look):
    for start, end in (((52, 72), (152, 138)), ((152, 72), (52, 138))):
        line(canvas, METAL_DARK, start, end, 8)
    circle(canvas, METAL, (102, 105), 13)

def hood(canvas, look):
    polygon(canvas, "#8C4B3C", (60, 44), (66, 22), (88, 16), (108, 24), (114, 44))

def beam(canvas, lifted):
    pole(canvas, lifted, WOOD, 28)

def draw(canvas, look):
    gargantuar(canvas, look, dress=chains, hat=hood, weapon=beam, back=imp)
