"""Pirates: striped shirts and bandanas."""
from display.zombie_models.shared import circle, ellipse, line, polygon, rect

SUIT, TROUSERS = "#F0EAD8", "#5B3D2A"
FLAG = "#2B2B2B"

def dress(canvas, look):
    for y in (92, 108, 124):
        rect(canvas, "#C4413A", (72, y, 56, 8))
    rect(canvas, "#3B2A1C", (72, 138, 56, 8))

def hat(canvas, look):
    polygon(canvas, "#C4413A", (66, 42), (72, 26), (98, 20), (124, 26), (131, 42))
    polygon(canvas, "#C4413A", (128, 34), (150, 30), (146, 46), (130, 42))

# A skull with two bones
def flag(canvas, x, y):
    for side in (-1, 1):
        line(canvas, "#F4F0E2", (x - 13 * side, y + 14), (x + 13 * side, y + 6), 4)
    ellipse(canvas, "#F4F0E2", (x - 11, y - 15, 22, 20))
    for side in (-1, 1):
        circle(canvas, "#2B2B2B", (x + 5 * side, y - 5), 3)
