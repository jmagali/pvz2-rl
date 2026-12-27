"""Mummies: wrapped in bandages, with stone or golden things on their heads."""
from display.zombie_models.shared import BLACK, GOLD, circle, ellipse, inner, polygon, rect

SKIN, SUIT, TROUSERS = "#A9B89A", "#E2D3AE", "#D3C297"

def dress(canvas, look):
    for y in (96, 112, 128):
        inner(canvas, (74, y + 8), (126, y - 4), width=3)

def hat(canvas, look):
    for left, right in (((68, 42), (128, 32)), ((72, 33), (122, 25))):
        inner(canvas, left, right, width=3)

def cone(canvas):
    polygon(canvas, "#F07A1A", (66, 38), (130, 38), (98, 9))
    polygon(canvas, "#F7B46B", (78, 30), (118, 30), (112, 22), (84, 22))

# A pot of clay instead of a bucket
def bucket(canvas):
    rect(canvas, "#8C959D", (66, 10, 66, 34), 8)
    rect(canvas, GOLD, (66, 30, 66, 8))

# An eye
def flag(canvas, x, y):
    ellipse(canvas, "#F6E7B8", (x - 17, y - 9, 34, 18))
    circle(canvas, BLACK, (x, y), 6)
