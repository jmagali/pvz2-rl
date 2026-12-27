"""Swashbuckler Zombie: a pirate with a red coat and a feather on his hat."""
from display.zombie_models.shared import GOLD, METAL, dressed, line, polygon, rect

def coat(canvas, look):
    polygon(canvas, "#A8322D", (72, 86), (88, 86), (90, 158), (64, 158))
    polygon(canvas, "#A8322D", (128, 86), (110, 86), (108, 158), (136, 158))
    rect(canvas, GOLD, (84, 128, 28, 10))

def hat(canvas, look):
    polygon(canvas, "#3B2A1C", (50, 40), (68, 14), (98, 24), (130, 12), (148, 40))
    polygon(canvas, "#6FE3F0", (118, 26), (140, 2), (166, 6), (138, 24))

def draw(canvas, look):
    dressed(canvas, look, dress=coat, hat=hat)
    line(canvas, METAL, (36, 104), (20, 44), 8)
