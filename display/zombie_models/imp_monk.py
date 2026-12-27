"""Imp Monk Zombie: a small zombie in a brown habit."""
from display.zombie_models.shared import imp, line, polygon

def habit(canvas, look):
    polygon(canvas, "#6B4A2E", (74, 84), (126, 84), (136, 172), (64, 172))
    line(canvas, "#E8DCC0", (72, 128), (128, 128), 7)

def hair(canvas, look):
    polygon(canvas, "#4A3222", (64, 48), (70, 30), (126, 30), (134, 50), (122, 40), (76, 40))

def draw(canvas, look):
    imp(canvas, look, suit="#6B4A2E", dress=habit, hat=hair)
