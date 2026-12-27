"""MC Zom-B: swings a microphone, and wears a gold chain."""
import pygame
from display.zombie_models.shared import GOLD, METAL, circle, dressed, ellipse, eyes, line, rect

def cap(canvas, look):
    ellipse(canvas, "#D8362A", (62, 14, 72, 44))
    rect(canvas, "#D8362A", (40, 34, 62, 11), 5)
    eyes(canvas)

def chain(canvas, look):
    pygame.draw.arc(canvas, GOLD, (76, 62, 46, 62), 3.2, 6.2, 7)
    circle(canvas, GOLD, (98, 124), 11)

def draw(canvas, look):
    dressed(canvas, look, suit="#2B2B33", trousers="#3E6FC4", dress=chain, hat=cap)
    line(canvas, "#4A525A", (30, 118), (24, 88), 10)
    circle(canvas, METAL, (23, 80), 13)
