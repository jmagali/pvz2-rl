"""Knight Zombie: a metal helmet with a feather, and armour."""
from display.zombie_models.shared import METAL, METAL_DARK, circle, dressed, eyes, line, polygon, rect

def helmet(canvas, look):
    polygon(canvas, "#C4413A", (98, 16), (112, 0), (150, 10), (146, 34), (120, 22))
    circle(canvas, METAL, (98, 54), 37)
    rect(canvas, "#2E343A", (62, 46, 66, 26), 6)
    eyes(canvas)
    line(canvas, METAL, (94, 46), (94, 90), 7)
    line(canvas, METAL_DARK, (62, 44), (132, 44), 5)

def armour(canvas, look):
    rect(canvas, METAL, (72, 86, 56, 48), 10)
    rect(canvas, "#C4413A", (90, 88, 18, 60))

def draw(canvas, look):
    dressed(canvas, look, dress=armour, hat=helmet)
