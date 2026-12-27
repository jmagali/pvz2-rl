"""Sloth Gargantuar: a cave zombie in the fur of a sloth, who hits with a tree trunk. Three imps ride on him."""
from display.zombie_models.shared import circle, ellipse, gargantuar, imp, pole, polygon

SIZE = 1.5

def fur(canvas, look):
    for x in range(48, 150, 20):
        polygon(canvas, "#8A6A48", (x, 138), (x + 22, 138), (x + 10, 166))
    ellipse(canvas, "#C9A97A", (66, 84, 62, 58))

def hood(canvas, look):
    polygon(canvas, "#8A6A48", (54, 62), (56, 26), (86, 10), (116, 26), (118, 64), (106, 62), (104, 34), (68, 34), (66, 60))

def trunk(canvas, lifted):
    pole(canvas, lifted, "#6B4A2E", 28, lambda canvas, end: circle(canvas, "#C9A97A", end, 10))

def draw(canvas, look):
    gargantuar(canvas, look, suit="#8A6A48", dress=fur, hat=hood, weapon=trunk, back=imp)
