"""Jurassic Fossilhead: a stone with a fossil in it on his head."""
import pygame
from display.zombie_models.shared import circle, dressed, eyes, polygon

def fossil(canvas, look):
    polygon(canvas, "#A89C86", (52, 84), (46, 38), (64, 8), (108, 0), (144, 18), (152, 62), (140, 88))
    pygame.draw.arc(canvas, "#6E6452", (102, 8, 36, 32), 0, 5, 6)
    circle(canvas, "#6E6452", (120, 24), 5)
    eyes(canvas)

def draw(canvas, look):
    dressed(canvas, look, on_head=fossil)
