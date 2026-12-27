"""Drawings of the plants from Dark Ages."""
import pygame
from display.plant_models.shared import draw_mushroom

# "size" is how often it has grown
def draw_sun_shroom(canvas, size=0):
    scale = (0.6, 0.8, 1)[size]
    draw_mushroom(canvas, "#F2A81D", scale)
    for x, y, radius in ((-48, 112, 13), (2, 132, 15), (50, 112, 13)):
        pygame.draw.circle(canvas, "#FFE98A", (100 + x * scale, 180 - y * scale), radius * scale)

MODELS = {
    "sunshroom": draw_sun_shroom
}
