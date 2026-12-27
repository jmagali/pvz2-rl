"""Dodo Rider Zombie: a small zombie on a fat blue bird."""
import pygame
from display.zombie_models.shared import Look, circle, dressed, ellipse, eye, line, polygon

HOVER = 0.3

def draw(canvas, look):
    rider = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    dressed(rider, Look(world=look.world, tint=look.tint))
    canvas.blit(pygame.transform.smoothscale(rider, (112, 112)), (62, 0))
    step = round(14 * look.swing)
    for x, move in ((98, step), (126, -step)):
        line(canvas, "#F2A53A", (x, 154), (x - move, 184), 10)
    ellipse(canvas, "#5D86B0", (56, 84, 122, 78))
    polygon(canvas, "#4A6F96", (100, 104), (158, 100 - step), (146, 140))
    line(canvas, "#5D86B0", (68, 114), (52, 74), 26)
    circle(canvas, "#5D86B0", (50, 66), 24)
    polygon(canvas, "#F2A53A", (34, 56), (34, 80), (2, 88), (10, 68))
    eye(canvas, 46, 60, 9)
