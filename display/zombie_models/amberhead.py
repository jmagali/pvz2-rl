"""Amberhead Zombie: his head is stuck in amber."""
import pygame
from display.zombie_models.shared import dressed, line, polygon

def amber(canvas, look):
    glow = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    polygon(glow, (242, 160, 30, 120), (54, 90), (46, 42), (66, 6), (112, 0), (148, 26), (152, 68), (138, 92))
    canvas.blit(glow, (0, 0))
    pygame.draw.polygon(canvas, "#F2A01E", ((54, 90), (46, 42), (66, 6), (112, 0), (148, 26), (152, 68), (138, 92)), 9)
    line(canvas, "#FFE9A8", (66, 32), (80, 18), 7)

def draw(canvas, look):
    dressed(canvas, look, on_head=amber)
