"""Fisherman Zombie: a yellow raincoat and a long fishing rod."""
import pygame
from display.zombie_models.shared import WOOD, circle, dressed, ellipse, line, polygon, rect

def coat(canvas, look):
    polygon(canvas, "#F2C230", (72, 84), (128, 84), (138, 162), (62, 162))
    for y in (100, 118, 136):
        circle(canvas, "#8A5624", (96, y), 4)

def hat(canvas, look):
    ellipse(canvas, "#F2C230", (50, 28, 98, 19))
    rect(canvas, "#F2C230", (68, 8, 62, 32), 16)

def draw(canvas, look):
    dressed(canvas, look, suit="#F2C230", trousers="#4A6A52", dress=coat, hat=hat)
    line(canvas, WOOD, (44, 120), (12, 18), 6)
    pygame.draw.line(canvas, "#F4F7FA", (12, 18), (8, 128), 4)
    circle(canvas, "#D8362A", (9, 132), 8)

# The line goes out to the plant and comes back
def fishing_line(screen, box, size, strength):
    box.normalize()
    reach = min(1, 2 * strength, 2 * (1 - strength) + 0.4)
    end = box.right - box.width * reach
    pygame.draw.line(screen, "#F4F7FA", (box.right, box.top), (end, box.centery), max(size // 40, 2))
    pygame.draw.circle(screen, "#D8362A", (end, box.centery), size * 0.07)

EFFECTS = {"fishing_line": fishing_line}
