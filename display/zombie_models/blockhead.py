"""Blockhead Zombie: his head is stuck in a big block of ice."""
import pygame
from display.zombie_models.shared import dressed, line, rect

def block(canvas, look):
    ice = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    rect(ice, (150, 210, 240, 130), (48, 2, 102, 88), 10)
    line(ice, (255, 255, 255, 220), (62, 30), (84, 14), 8)
    line(ice, (255, 255, 255, 220), (116, 80), (138, 62), 8)
    canvas.blit(ice, (0, 0))
    pygame.draw.rect(canvas, "#D6F1FF", (48, 2, 102, 88), 7, border_radius=10)

def draw(canvas, look):
    dressed(canvas, look, on_head=block)
