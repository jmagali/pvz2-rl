"""Ra Zombie: a golden sun disc on his head and a staff that glows while he pulls in sun."""
from display.zombie_models.shared import GOLD, STOLEN_SUN, circle, dressed, line, polygon, rect

def staff(canvas, look):
    line(canvas, GOLD, (30, 184), (30, 60), 8)
    circle(canvas, "#FFF2A8" if look.state else GOLD, (30, 48), 20 if look.state else 15)
    circle(canvas, "#E4572E", (30, 48), 7)

def disc(canvas, look):
    polygon(canvas, "#2F6FB0", (62, 78), (64, 30), (98, 18), (132, 30), (136, 84), (122, 80), (120, 42), (76, 38))
    rect(canvas, GOLD, (66, 32, 64, 9))
    circle(canvas, "#E4572E", (98, 16), 14)

def draw(canvas, look):
    staff(canvas, look)
    dressed(canvas, look, hat=disc)

EFFECTS = {"stolen_sun": STOLEN_SUN}
