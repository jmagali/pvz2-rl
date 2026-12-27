"""The tent that an Imp Porter sets up, with something in the dark inside."""
from display.zombie_models.shared import WOOD, draw_eyes, line, polygon

def draw(canvas, look):
    polygon(canvas, "#C7A25C", (6, 184), (100, 34), (194, 184))
    polygon(canvas, "#A8823E", (100, 34), (194, 184), (142, 184))
    polygon(canvas, "#2B2118", (58, 184), (96, 82), (130, 184))
    line(canvas, WOOD, (100, 38), (100, 14), 6)
    polygon(canvas, "#3E7D4A", (100, 12), (100, 32), (134, 22))
    draw_eyes(canvas, (86, 150, 8), (106, 150, 8), look=(-1, 0))
