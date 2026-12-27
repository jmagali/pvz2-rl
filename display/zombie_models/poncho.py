"""Poncho Zombie: a striped poncho, with nothing under it."""
from display.zombie_models.shared import dressed, polygon

def poncho(canvas, look):
    polygon(canvas, "#C4413A", (80, 82), (118, 82), (150, 146), (50, 146))
    polygon(canvas, "#F2A53A", (69, 104), (129, 104), (136, 116), (63, 116))
    polygon(canvas, "#3F8F7B", (58, 126), (142, 126), (147, 137), (53, 137))

def draw(canvas, look):
    dressed(canvas, look, dress=poncho)
