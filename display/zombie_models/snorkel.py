"""Snorkel Zombie: with a mask and a snorkel."""
import pygame
from display.zombie_models.shared import dressed, line, rect

def mask(canvas, look):
    glass = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    rect(glass, (110, 210, 240, 90), (62, 40, 66, 36), 12)
    canvas.blit(glass, (0, 0))
    pygame.draw.rect(canvas, "#F2A53A", (60, 38, 70, 40), 6, border_radius=14)
    for start, end in (((136, 84), (136, 12)), ((136, 84), (112, 84))):
        line(canvas, "#F2A53A", start, end, 8)
    line(canvas, "#D8362A", (136, 18), (136, 8), 9)

def draw(canvas, look):
    dressed(canvas, look._replace(variant=0), on_head=mask)
