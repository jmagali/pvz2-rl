"""Adventurers: khaki shirts, pockets, a pith helmet and a rucksack."""
from display.zombie_models.shared import GOLD, ellipse, line, polygon, rect

SUIT, TROUSERS = "#C7B27C", "#8C7746"
FLAG = "#3E7D4A"

def dress(canvas, look):
    rect(canvas, "#7A5630", (122, 90, 18, 46), 6)
    line(canvas, "#7A5630", (118, 88), (84, 140), 7)
    rect(canvas, "#A8935E", (80, 98, 16, 16), 3)

def hat(canvas, look):
    ellipse(canvas, "#E3D3A0", (54, 28, 90, 16))
    ellipse(canvas, "#E3D3A0", (68, 6, 62, 42))
    rect(canvas, "#7A5630", (68, 28, 62, 6))

def cone(canvas):
    polygon(canvas, "#F07A1A", (68, 28), (128, 28), (98, 2))

def bucket(canvas):
    polygon(canvas, "#87919A", (66, 34), (130, 34), (122, 3), (74, 3))

# A temple
def flag(canvas, x, y):
    for i in range(4):
        rect(canvas, GOLD, (x - 16 + 4 * i, y + 8 - 8 * i, 32 - 8 * i, 8))
