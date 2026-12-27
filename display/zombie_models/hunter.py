"""Hunter Zombie: wears the head of a cat, and throws snowballs."""
from display.zombie_models.shared import circle, dressed, line, polygon, thrown

def cat(canvas, look):
    polygon(canvas, "#E0A03C", (60, 62), (62, 26), (98, 14), (134, 26), (138, 70), (124, 74), (122, 40), (76, 40), (72, 60))
    for x in (68, 128):
        polygon(canvas, "#E0A03C", (x - 11, 26), (x + 11, 26), (x, 2))
    for x in (82, 96, 110):
        line(canvas, "#7A4E26", (x, 20), (x, 32), 5)

def draw(canvas, look):
    dressed(canvas, look, hat=cat)
    circle(canvas, "#F4FAFF", (28, 92), 17)

def snowball(canvas):
    circle(canvas, "#F4FAFF", (100, 100), 70)
    circle(canvas, "#D3E8F7", (120, 122), 26)

EFFECTS = {"snowball": thrown(snowball, 0.25, 0.4)}
