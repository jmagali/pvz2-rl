"""Drawings of the plants from Neon Mixtape Tour."""
import pygame
from display.plant_models.shared import draw_eyes

def draw_phat_beet(canvas):
    for x, tip in ((74, 34), (100, 16), (126, 34)):
        pygame.draw.ellipse(canvas, "#4F9A3C", (x - 17, tip, 34, 66))
        pygame.draw.line(canvas, "#D6457F", (100, 88), (x, tip + 14), 6)
    pygame.draw.polygon(canvas, "#8E1F55", [(76, 160), (124, 160), (100, 190)])
    pygame.draw.ellipse(canvas, "#8E1F55", (30, 72, 140, 104))
    pygame.draw.ellipse(canvas, "#B8437C", (48, 82, 40, 22))
    draw_eyes(canvas, (78, 114, 17), (122, 114, 17))

MODELS = {
    "phatbeet": draw_phat_beet
}
