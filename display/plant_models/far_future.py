"""Drawings of the plants from Far Future."""
import pygame
from display.plant_models.shared import LEAF, draw_eyes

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

MODELS = {
    "laserbean": draw_laser_bean
}
