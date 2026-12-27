"""Balloon Zombie: hangs from a red balloon. The state says that it popped."""
import pygame
from display.zombie_models.shared import dressed, ellipse, polygon, small

SIZE = 1.25
HOVER = 0.15

def draw(canvas, look):
    if look.state:
        small(canvas, dressed, look, 0.8)
        return
    pygame.draw.line(canvas, "#F4F0E2", (118, 108), (112, 74), 4)
    small(canvas, lambda whole, look: dressed(whole, look, arms="up"), look, 0.7)
    ellipse(canvas, "#D8362A", (74, 0, 72, 80))
    polygon(canvas, "#D8362A", (104, 88), (118, 88), (111, 76))
    ellipse(canvas, "#F08A80", (86, 12, 18, 26))
