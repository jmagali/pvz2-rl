"""Zombies on holiday: some in swimming trunks with a big quiff, and some in a swimsuit with flowers in their hair."""
from display.zombie_models.shared import circle, ellipse, polygon, rect

SUIT, TROUSERS = "#B9C4AE", "#E7743C"
FLAG = "#2F9FC4"

def dress(canvas, look):
    if look.variant:
        rect(canvas, "#D9468C", (74, 92, 48, 16), 7)
        rect(canvas, "#D9468C", (72, 130, 56, 18), 8)
    else:
        rect(canvas, "#E7743C", (72, 126, 56, 26), 8)
        for x, y in ((84, 136), (102, 142), (118, 134)):
            circle(canvas, "#FFE48A", (x, y), 5)

def hat(canvas, look):
    if look.variant:
        polygon(canvas, "#E0B84A", (96, 22), (126, 26), (142, 56), (146, 92), (126, 82), (124, 44))
        for x, y in ((114, 20), (126, 28), (112, 34)):
            circle(canvas, "#F48FBF", (x, y), 8)
        circle(canvas, "#FFE48A", (118, 27), 6)
    else:
        ellipse(canvas, "#4A3222", (56, 10, 64, 26))
        ellipse(canvas, "#4A3222", (84, 16, 48, 30))

# A palm tree
def flag(canvas, x, y):
    polygon(canvas, "#8A5624", (x - 3, y - 4), (x + 3, y - 4), (x + 6, y + 17), (x - 1, y + 17))
    for dx, dy in ((-15, -3), (-10, -13), (10, -13), (15, -3)):
        polygon(canvas, "#7BD05A", (x, y - 7), (x + dx, y + dy), (x + dx * 0.5, y + dy - 6))
