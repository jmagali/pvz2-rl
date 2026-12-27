"""All-Star Zombie: a football player. The state says that he has already run into a plant."""
from display.zombie_models.shared import SKIN, TINTS, circle, dressed, eyes, line, rect

SIZE = 1.1

def helmet(canvas, look):
    circle(canvas, "#C4413A", (100, 48), 38)
    rect(canvas, TINTS[look.tint][0] if look.tint else SKIN, (62, 42, 62, 34), 12)
    eyes(canvas)
    for y in (78, 88):
        line(canvas, "#F4F7FA", (58, y), (106, y), 5)
    line(canvas, "#F4F7FA", (104, 12), (134, 32), 8)

def shirt(canvas, look):
    for x in (68, 130):
        circle(canvas, "#C4413A", (x, 96), 19)
    rect(canvas, "#F4F7FA", (90, 104, 9, 30))
    rect(canvas, "#F4F7FA", (106, 104, 9, 30))

def draw(canvas, look):
    dressed(canvas, look, suit="#C4413A", trousers="#F4F7FA", dress=shirt, hat=helmet)
