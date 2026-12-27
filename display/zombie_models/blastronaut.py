"""Blastronaut Zombie: a space suit with a glass helmet and a big rocket."""
import pygame
from display.zombie_models.shared import circle, figure, polygon, rect

HOVER = 0.22

def helmet(canvas, look):
    glass = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    circle(glass, (160, 225, 245, 90), (98, 54), 44)
    canvas.blit(glass, (0, 0))
    pygame.draw.circle(canvas, "#F4F7FA", (98, 54), 46, 7)

def suit(canvas, look):
    rect(canvas, "#E4572E", (72, 122, 56, 9))
    rect(canvas, "#3E7FC4", (84, 98, 30, 16), 3)

def draw(canvas, look):
    polygon(canvas, "#F2671F", (124, 146), (164, 146), (144, 190 + round(8 * look.swing)))
    rect(canvas, "#E4572E", (126, 66, 36, 82), 16)
    figure(canvas, look, "#F4F7FA", "#D3DAE2", dress=suit, hat=helmet)
