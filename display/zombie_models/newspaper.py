"""Newspaper Zombie: reads his newspaper. Without it he is very angry."""
import pygame
from display.zombie_models.shared import BLACK, dressed, inner, line, polygon

def glasses(canvas, look):
    for x in (80, 108):
        pygame.draw.circle(canvas, "#C4413A" if look.state else BLACK, (x, 58), 18, 5)
    polygon(canvas, "#E8E2D0", (124, 30), (142, 34), (138, 58), (128, 50))
    polygon(canvas, "#E8E2D0", (62, 40), (54, 52), (62, 60))
    if look.state:
        line(canvas, BLACK, (64, 32), (88, 42), 6)
        line(canvas, BLACK, (124, 32), (100, 42), 6)

def draw(canvas, look):
    dressed(canvas, look, hat=glasses)
    if not look.state:
        polygon(canvas, "#F0EAD8", (10, 82), (44, 76), (78, 82), (78, 150), (44, 144), (10, 150))
        inner(canvas, (44, 76), (44, 144), width=3)
        for y in (92, 104, 116, 128):
            line(canvas, "#8A8F96", (18, y + 1), (37, y - 2), 3)
            line(canvas, "#8A8F96", (51, y - 2), (70, y + 1), 3)
