"""Cowboys: vests, neckerchiefs and hats."""
from display.zombie_models.shared import GOLD, circle, ellipse, polygon, rect

SUIT, TROUSERS = "#C9A97A", "#4C5F82"

def dress(canvas, look):
    polygon(canvas, "#7A4A28", (72, 88), (88, 86), (92, 144), (72, 144))
    polygon(canvas, "#7A4A28", (128, 88), (112, 86), (108, 144), (128, 144))
    polygon(canvas, "#C4413A", (78, 84), (120, 84), (98, 104))

def hat(canvas, look):
    ellipse(canvas, "#7A4A28", (50, 28, 96, 18))
    rect(canvas, "#7A4A28", (74, 6, 50, 32), 12)
    rect(canvas, "#C4413A", (74, 26, 50, 7))

def cone(canvas):
    polygon(canvas, "#F07A1A", (70, 26), (126, 26), (98, 2))

def bucket(canvas):
    polygon(canvas, "#87919A", (66, 34), (130, 34), (122, 3), (74, 3))

# The star of a sheriff
def flag(canvas, x, y):
    polygon(canvas, GOLD, (x, y - 16), (x + 14, y + 9), (x - 14, y + 9))
    polygon(canvas, GOLD, (x, y + 16), (x + 14, y - 8), (x - 14, y - 8))
    circle(canvas, "#C98F1E", (x, y), 5)
