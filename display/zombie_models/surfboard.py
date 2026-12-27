"""A surfboard that sticks in the ground."""
from display.zombie_models.shared import circle, ellipse, line

def draw(canvas, look):
    ellipse(canvas, "#F6E36B", (68, 4, 60, 176))
    line(canvas, "#E4572E", (98, 24), (98, 160), 8)
    circle(canvas, "#2F9FC4", (98, 92), 14)
    ellipse(canvas, "#D9BE86", (54, 164, 90, 24))
