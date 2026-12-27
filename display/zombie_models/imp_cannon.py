"""Imp Cannon: a ship's cannon on wheels, with an imp inside."""
from display.zombie_models.shared import GOLD, WOOD, circle, dressed, line, polygon, small

def draw(canvas, look):
    small(canvas, lambda whole, look: dressed(whole, look, arms=None), look, 0.42)
    polygon(canvas, "#4A525A", (22, 58), (40, 34), (172, 92), (158, 150), (120, 158))
    polygon(canvas, "#2E343A", (12, 62), (38, 26), (52, 36), (28, 72))
    line(canvas, GOLD, (76, 58), (62, 96), 9)
    line(canvas, GOLD, (138, 84), (118, 128), 9)
    circle(canvas, WOOD, (126, 156), 30)
    circle(canvas, "#5B3D2A", (126, 156), 11)
    line(canvas, "#C9B48A", (166, 90), (182, 70), 6)
    circle(canvas, "#FFB21F" if look.pose % 4 < 2 else "#F2671F", (183, 67), 8)
