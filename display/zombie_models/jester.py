"""Jester Zombie: a cap with bells. He turns around while he spins."""
import pygame
from display.zombie_models.shared import GOLD, circle, dressed, polygon, rect

def cap(canvas, look):
    for colour, tip in (("#8E3FA8", (48, 14)), ("#F2A53A", (104, 0)), ("#8E3FA8", (156, 20))):
        polygon(canvas, colour, (66, 42), (tip[0] - 4, tip[1]), (tip[0] + 8, tip[1]), (132, 42))
        circle(canvas, GOLD, tip, 9)

def suit(canvas, look):
    rect(canvas, "#8E3FA8", (72, 84, 28, 62), 10)
    for x in (72, 90, 108):
        polygon(canvas, "#F2A53A", (x, 84), (x + 20, 84), (x + 10, 106))

def draw(canvas, look):
    whole = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    dressed(whole, look, suit="#3FAE7B", trousers="#8E3FA8", dress=suit, hat=cap, arms="up" if look.state else "reach")
    if look.state:
        # He gets narrower and wider, as if he turned around
        width = max(round(200 * abs(look.swing)), 40)
        whole = pygame.transform.flip(pygame.transform.smoothscale(whole, (width, 200)), look.swing < 0, False)
        canvas.blit(whole, (100 - width // 2, 0))
    else:
        canvas.blit(whole, (0, 0))
