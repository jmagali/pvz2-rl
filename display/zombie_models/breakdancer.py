"""Breakdancer Zombie: a tracksuit, a headband and one leg in the air."""
from display.zombie_models.shared import circle, dressed, eyes, line, polygon, rect

def suit(canvas, look):
    polygon(canvas, "#F5E663", (72, 86), (98, 112), (128, 86), (128, 98), (98, 126), (72, 98))

def hair(canvas, look):
    circle(canvas, "#3B2A1C", (98, 26), 26)
    for x in (72, 124):
        circle(canvas, "#3B2A1C", (x, 36), 15)
    rect(canvas, "#D9399F", (64, 32, 68, 12), 5)
    eyes(canvas)

def draw(canvas, look):
    line(canvas, "#E4572E", (90, 136), (46, 152 - round(16 * look.swing)), 17)
    dressed(canvas, look, suit="#E4572E", trousers="#E4572E", dress=suit, hat=hair)
