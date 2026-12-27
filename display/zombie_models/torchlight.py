"""Torchlight Zombie: a strong runner in red and gold, with a big torch that something cold can put out."""
from display.zombie_models.shared import GOLD, circle, dressed, line, polygon, rect

def torch(canvas, look, x=26, y=78):
    polygon(canvas, GOLD, (x - 14, y), (x + 14, y), (x + 5, y + 44), (x - 5, y + 44))
    if look.state:
        circle(canvas, "#4A4A4A", (x, y - 4), 11)
        return
    lean = round(6 * look.swing)
    polygon(canvas, "#E4352B", (x - 22, y - 2), (x + 22, y - 2), (x + 16, y - 34), (x + lean, y - 68), (x - 15, y - 30))
    polygon(canvas, "#FFD23E", (x - 12, y - 2), (x + 12, y - 2), (x + lean, y - 44))

def sash(canvas, look):
    line(canvas, "#C4413A", (78, 90), (122, 138), 12)

def crown(canvas, look):
    rect(canvas, GOLD, (65, 26, 66, 14), 4)
    for x in (70, 92, 114):
        polygon(canvas, "#C4413A", (x, 26), (x + 12, 26), (x + 14, 2))

def draw(canvas, look):
    dressed(canvas, look, extra=sash, hat=crown)
    torch(canvas, look)
