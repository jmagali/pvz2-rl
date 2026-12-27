"""Imp: a small zombie in a striped jumper."""
from display.zombie_models.shared import imp, rect

def stripes(canvas, look):
    for y in (94, 114, 134):
        rect(canvas, "#C4413A", (72, y, 56, 9))

def draw(canvas, look):
    imp(canvas, look, suit="#E8E2D0", dress=stripes)
