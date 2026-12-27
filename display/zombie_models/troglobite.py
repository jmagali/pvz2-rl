"""Troglobite: an old man with a long beard who pushes blocks of ice."""
from display.zombie_models.shared import dressed, polygon

def beard(canvas, look):
    polygon(canvas, "#E8E2D0", (66, 70), (130, 70), (124, 112), (98, 146), (74, 112))
    polygon(canvas, "#E8E2D0", (62, 50), (66, 28), (98, 18), (130, 28), (134, 52), (122, 38), (74, 38))

def draw(canvas, look):
    dressed(canvas, look, hat=beard)
