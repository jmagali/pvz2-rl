"""Zombie Bull: a big bull with a rider. The state says that the rider is gone."""
import pygame
from display.zombie_models.shared import BLACK, GOLD, Look, TINTS, circle, draw_eyes, dressed, ellipse, line

SIZE = 1.15

def draw(canvas, look):
    stride = round(16 * look.swing)
    if not look.state:
        rider = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
        dressed(rider, Look(world=look.world))
        canvas.blit(pygame.transform.smoothscale(rider, (100, 100)), (72, 0))
    skin, body, legs = TINTS[look.tint] if look.tint else ("#D9B08C", "#7A4A34", "#5B3626")
    for x, move in ((66, stride), (90, -stride), (142, stride), (162, -stride)):
        line(canvas, legs, (x, 140), (x - move, 184), 15)
    ellipse(canvas, body, (48, 76, 136, 82))
    line(canvas, body, (180, 100), (194, 142), 7)
    circle(canvas, body, (52, 108), 32)
    ellipse(canvas, skin, (16, 112, 50, 34))
    circle(canvas, BLACK, (28, 126), 4)
    circle(canvas, GOLD, (22, 138), 7)
    for start, end in (((38, 82), (18, 62)), ((66, 80), (80, 58))):
        line(canvas, "#F4F0E2", start, end, 11)
    draw_eyes(canvas, (40, 100, 9), (62, 100, 9), look=(-1, 0))
