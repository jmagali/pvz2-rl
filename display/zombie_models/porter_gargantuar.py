"""Porter Gargantuar: carries all the luggage, and hits with a rolled-up tent."""
from display.zombie_models.shared import circle, ellipse, gargantuar, imp, line, pole, rect

SIZE = 1.45

def straps(canvas, look):
    rect(canvas, "#8A5230", (132, 58, 40, 76), 12)
    line(canvas, "#6B3A1E", (74, 62), (74, 148), 9)
    line(canvas, "#6B3A1E", (128, 62), (128, 148), 9)

def hat(canvas, look):
    ellipse(canvas, "#E3D3A0", (52, 26, 70, 14))
    ellipse(canvas, "#E3D3A0", (62, 8, 50, 32))

def tent(canvas, lifted):
    pole(canvas, lifted, "#C4413A", 30, lambda canvas, end: circle(canvas, "#F6D7A0", end, 11))

def draw(canvas, look):
    gargantuar(canvas, look, dress=straps, hat=hat, weapon=tent, back=imp)
