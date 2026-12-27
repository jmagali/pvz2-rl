"""Drawings of the plants from Far Future."""
import pygame
from display.plant_models.shared import LEAF, draw_ball, draw_eyes

# The laser comes out of its eyes, which glow red
def draw_laser_bean(canvas):
    pygame.draw.ellipse(canvas, LEAF, (50, 160, 96, 22))
    for x, y, radius in ((110, 62, 40), (92, 80, 40), (86, 100, 40), (92, 122, 40), (108, 138, 38)):
        pygame.draw.circle(canvas, "#A6CF42", (x, y), radius)
    pygame.draw.line(canvas, "#D9F08E", (62, 88), (62, 112), 9)
    pygame.draw.line(canvas, LEAF, (108, 28), (92, 18), 9)
    for x in (104, 140):
        pygame.draw.circle(canvas, "#E8452A", (x, 74), 25)
    draw_eyes(canvas, (104, 74, 14), (140, 74, 14), look=(1, 0))

# "empty" is 1 while it charges its shot
def draw_citron(canvas, empty=0):
    pygame.draw.ellipse(canvas, LEAF, (38, 158, 116, 24))
    pygame.draw.circle(canvas, "#F28A1C", (94, 104), 66)
    pygame.draw.circle(canvas, "#F9B04A", (70, 70), 15)
    pygame.draw.line(canvas, LEAF, (94, 42), (94, 24), 10)
    pygame.draw.ellipse(canvas, "#4E9A35", (94, 14, 52, 24))
    # Its shot, or only a spark of it
    pygame.draw.circle(canvas, "#9C4F10", (150, 82), 30)
    if empty:
        pygame.draw.circle(canvas, "#3FB7C9", (152, 82), 9)
    else:
        pygame.draw.circle(canvas, "#3FD0E0", (154, 82), 27)
        pygame.draw.circle(canvas, "#D9FBFF", (154, 82), 14)
    draw_eyes(canvas, (64, 90, 16), (100, 90, 16), look=(1, 0))

MODELS = {
    "laserbean": draw_laser_bean,
    "citron": draw_citron
}

def draw_plasma(canvas):
    draw_ball(canvas, "#3FD0E0", "#8CEBF5")
    pygame.draw.circle(canvas, "#D9FBFF", (108, 104), 44)

SHOTS = {
    "citron": (draw_plasma, 0.34, False)
}
