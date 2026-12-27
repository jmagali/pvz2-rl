"""Gargantuar Pirate: wears a bandana, and hits with a shark on a pole."""
from display.zombie_models.shared import ellipse, eye, gargantuar, imp, polygon, rect

SIZE = 1.45

def shirt(canvas, look):
    for y in (72, 96, 120):
        rect(canvas, "#C4413A", (45, y, 114, 11))

def bandana(canvas, look):
    polygon(canvas, "#C4413A", (62, 40), (68, 24), (86, 18), (106, 26), (112, 40))
    polygon(canvas, "#C4413A", (108, 32), (126, 30), (120, 44))

def shark(canvas, lifted):
    x, y = (44, 16) if lifted else (30, 150)
    ellipse(canvas, "#7C93A8", (x - 28, y - 16, 76, 34))
    polygon(canvas, "#7C93A8", (x + 40, y), (x + 64, y - 20), (x + 60, y + 18))
    polygon(canvas, "#7C93A8", (x + 2, y - 14), (x + 22, y - 32), (x + 24, y - 12))
    eye(canvas, x - 12, y - 4, 5)

def draw(canvas, look):
    gargantuar(canvas, look, dress=shirt, hat=bandana, weapon=shark, back=imp)
