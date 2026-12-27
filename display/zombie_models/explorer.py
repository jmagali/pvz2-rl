"""Explorer Zombie: carries a burning torch in front of him, until something cold puts it out."""
from display.zombie_models.shared import WOOD, circle, dressed, line, polygon

def torch(canvas, look, x=26, y=84):
    line(canvas, WOOD, (x, y + 34), (x, y), 12)
    if look.state:
        circle(canvas, "#4A4A4A", (x, y - 4), 10)
        return
    lean = round(5 * look.swing)
    polygon(canvas, "#F2671F", (x - 19, y - 4), (x + 19, y - 4), (x + 12, y - 26), (x + lean, y - 54), (x - 13, y - 24))
    polygon(canvas, "#FFD23E", (x - 10, y - 4), (x + 10, y - 4), (x + lean, y - 34))

def headcloth(canvas, look):
    polygon(canvas, "#E8DCC0", (62, 76), (64, 32), (98, 18), (132, 32), (142, 92), (124, 84), (120, 42), (76, 40))
    line(canvas, "#C4413A", (68, 34), (128, 34), 8)

def draw(canvas, look):
    dressed(canvas, look, hat=headcloth)
    torch(canvas, look)
