"""Surfer Zombie: rides on his board (state 2), carries it (0), or has lost it (1)."""
import pygame
from display.zombie_models.shared import dressed, ellipse, line, polygon

# He only just floats above the waves
HOVER = 0.06

def board(canvas, box, lines):
    ellipse(canvas, "#F6E36B", box)
    line(canvas, "#E4572E", *lines, 6)

def hair(canvas, look):
    polygon(canvas, "#F0C84B", (62, 54), (66, 24), (98, 14), (130, 24), (140, 74), (124, 60), (122, 38), (76, 36))

def draw(canvas, look):
    if look.state == 2:
        whole = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
        dressed(whole, look._replace(variant=0, pose=4, eating=False), hat=hair, arms="up")
        canvas.blit(whole, (0, -12))
        board(canvas, (8, 160, 176, 24), ((30, 172), (166, 172)))
        return
    dressed(canvas, look._replace(variant=0), hat=hair)
    if look.state == 0:
        board(canvas, (20, 14, 38, 166), ((39, 34), (39, 160)))
