"""Boombox Zombie: carries a huge boombox on his shoulder. Its speakers move while it plays."""
from display.zombie_models.shared import circle, dressed, line, music, polygon, rect

def hair(canvas, look):
    polygon(canvas, "#2B2B33", (62, 52), (60, 24), (98, 10), (136, 24), (134, 54), (122, 38), (74, 38))
    rect(canvas, "#D8362A", (64, 32, 68, 10), 4)

def coat(canvas, look):
    polygon(canvas, "#B08A5A", (70, 84), (90, 84), (92, 166), (60, 166))
    polygon(canvas, "#B08A5A", (130, 84), (108, 84), (106, 166), (140, 166))

def draw(canvas, look):
    dressed(canvas, look, dress=coat, hat=hair, arms="up" if look.state else "reach")
    y = 2 if look.state else 84
    x = 20 if look.state else 4
    rect(canvas, "#4A525A", (x, y, 150 if look.state else 76, 46), 7)
    speakers = (x + 28, x + 122) if look.state else (x + 22, x + 56)
    for place in speakers:
        circle(canvas, "#1E2228", (place, y + 25), 18 if look.state and look.pose % 4 < 2 else 15)
        circle(canvas, "#6FE3F0", (place, y + 25), 6)

# Plants under his ballad sway with closed eyes
def notes(canvas):
    for x, y, colour in ((46, 40, "#FF6FC4"), (138, 20, "#6FE3F0"), (152, 74, "#FFE04A")):
        line(canvas, colour, (x + 9, y), (x + 9, y - 14), 5)
        circle(canvas, colour, (x, y), 10)

SPELLS = {"lulled": notes}
EFFECTS = {"music": music}
