"""Sunday Edition Zombie: with a much thicker newspaper. Without it he is even angrier."""
import pygame
from display.zombie_models.shared import BLACK, GOLD, circle, dressed, ellipse, inner, line, polygon, rect

def cap(canvas, look):
    ellipse(canvas, "#4A3A5E", (58, 12, 82, 32))
    circle(canvas, "#F4F0E2", (142, 30), 10)
    for x in (80, 108):
        pygame.draw.circle(canvas, "#C4413A" if look.state else GOLD, (x, 58), 18, 5)
    if look.state:
        line(canvas, BLACK, (64, 34), (88, 44), 6)
        line(canvas, BLACK, (124, 34), (100, 44), 6)

def robe(canvas, look):
    polygon(canvas, "#8C3B5A", (72, 84), (128, 84), (136, 166), (64, 166))
    line(canvas, GOLD, (72, 128), (128, 128), 7)

def draw(canvas, look):
    dressed(canvas, look, suit="#8C3B5A", dress=robe, hat=cap)
    if not look.state:
        for step in (12, 6, 0):
            polygon(canvas, "#D3CBB4" if step else "#F0EAD8", (2 + step, 74 - step), (44 + step, 66 - step), (86 + step, 74 - step), (86 + step, 158 - step), (44 + step, 150 - step), (2 + step, 158 - step))
        inner(canvas, (44, 66), (44, 150), width=3)
        rect(canvas, "#C4413A", (10, 82, 26, 18))
        for y in (112, 124, 136):
            line(canvas, "#8A8F96", (12, y + 1), (36, y - 2), 3)
        for y in (86, 100, 114, 128):
            line(canvas, "#8A8F96", (52, y - 2), (78, y + 1), 3)
