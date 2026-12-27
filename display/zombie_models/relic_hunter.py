"""Relic Hunter Zombie: with a whip, a brown hat and a leather jacket."""
import pygame
from display.zombie_models.shared import dressed, ellipse, polygon, rect

def jacket(canvas, look):
    polygon(canvas, "#6B3A1E", (72, 86), (90, 86), (92, 152), (68, 152))
    polygon(canvas, "#6B3A1E", (128, 86), (108, 86), (106, 152), (132, 152))

def hat(canvas, look):
    ellipse(canvas, "#6B3A1E", (48, 28, 100, 17))
    polygon(canvas, "#6B3A1E", (70, 36), (74, 8), (98, 14), (122, 8), (126, 36))
    rect(canvas, "#3B2A1C", (70, 28, 56, 7))

def draw(canvas, look):
    dressed(canvas, look, dress=jacket, hat=hat)
    pygame.draw.lines(canvas, "#4A3222", False, [(36, 102), (16, 78), (22, 48), (8, 30)], 8)
