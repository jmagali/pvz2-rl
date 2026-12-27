"""Zombies of the future: shiny suits with lights and an antenna."""
from display.zombie_models.shared import circle, inner, line, polygon, rect

SKIN, SUIT, TROUSERS = "#A9C0C4", "#DDE6EE", "#7C8BA6"
LIGHT = "#56E0EE"

def dress(canvas, look):
    polygon(canvas, "#8E7CC3", (72, 86), (98, 100), (128, 86), (128, 96), (98, 112), (72, 96))
    circle(canvas, LIGHT, (98, 124), 8)

def hat(canvas, look):
    line(canvas, "#8A97A8", (104, 26), (108, 8), 5)
    circle(canvas, LIGHT, (108, 8), 7)

def cone(canvas):
    polygon(canvas, "#F07A1A", (66, 38), (130, 38), (98, 9))
    polygon(canvas, LIGHT, (80, 28), (116, 28), (112, 21), (86, 21))

def bucket(canvas):
    polygon(canvas, "#AEB9C6", (64, 42), (132, 42), (122, 8), (74, 8))
    rect(canvas, LIGHT, (72, 24, 52, 6))

# A flash of lightning
def flag(canvas, x, y):
    polygon(canvas, LIGHT, (x + 4, y - 17), (x - 12, y + 3), (x - 1, y + 3), (x - 5, y + 18), (x + 12, y - 4), (x + 1, y - 4))
