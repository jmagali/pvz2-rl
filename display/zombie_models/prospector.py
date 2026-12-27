"""Prospector Zombie: dynamite with a burning fuse on his back. State 1 is behind the plants, and 2 with a fuse that went out."""
import pygame
from display.zombie_models.shared import circle, dressed, ellipse, line, polygon, rect

def beard(canvas, look):
    polygon(canvas, "#E8E2D0", (70, 74), (126, 74), (120, 108), (98, 128), (78, 108))
    ellipse(canvas, "#B98A4E", (50, 28, 96, 18))
    rect(canvas, "#B98A4E", (72, 8, 52, 30), 14)

def draw(canvas, look):
    whole = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    if look.state != 1:
        for x in (126, 140, 154):
            rect(whole, "#D8362A", (x, 84, 13, 52), 4)
        rect(whole, "#3B2A1C", (124, 104, 46, 9))
        line(whole, "#F4F0E2", (146, 84), (160, 62), 5)
        if look.state == 0:
            circle(whole, "#FFB21F" if look.pose % 4 < 2 else "#FFF2A8", (162, 58), 10)
    dressed(whole, look, hat=beard)
    # Behind the plants he walks to the right
    canvas.blit(pygame.transform.flip(whole, True, False) if look.state == 1 else whole, (0, 0))
