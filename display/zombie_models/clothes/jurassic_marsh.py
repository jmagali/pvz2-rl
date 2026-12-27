"""Cave people of the marsh: leaves, green furs and a tooth on a string."""
from display.zombie_models.shared import line, polygon

SKIN, SUIT, TROUSERS = "#A8BC8C", "#6F8F3C", "#A8BC8C"
FLAG = "#7A9A3A"

def dress(canvas, look):
    for x in range(70, 130, 15):
        polygon(canvas, "#4B7A2E", (x, 134), (x + 16, 134), (x + 8, 164))
    line(canvas, "#7A4E26", (80, 86), (98, 104), 4)
    line(canvas, "#7A4E26", (118, 86), (98, 104), 4)
    polygon(canvas, "#F4F0E2", (92, 102), (104, 102), (98, 120))

def hat(canvas, look):
    for dx in (-26, -9, 9, 26):
        polygon(canvas, "#4B7A2E", (98 + dx - 10, 36), (98 + dx + 10, 36), (98 + dx * 1.3, 6))
    line(canvas, "#7A4E26", (68, 36), (128, 36), 7)

def cone(canvas):
    polygon(canvas, "#F07A1A", (66, 38), (130, 38), (98, 5))

def bucket(canvas):
    polygon(canvas, "#87919A", (64, 42), (132, 42), (122, 6), (74, 6))

# The footprint of a dinosaur
def flag(canvas, x, y):
    for dx in (-12, 0, 12):
        line(canvas, "#3E2F1C", (x, y + 10), (x + dx, y - 12), 7)
