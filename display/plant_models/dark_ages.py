"""Drawings of the plants from Dark Ages."""
import pygame
from display.plant_models.shared import LEAF, SUN_COLOUR, draw_ball, draw_eyes, draw_mushroom

# "size" is how often it has grown
def draw_sun_shroom(canvas, size=0):
    scale = (0.6, 0.8, 1)[size]
    draw_mushroom(canvas, "#F2A81D", scale)
    for x, y, radius in ((-48, 112, 13), (2, 132, 15), (50, 112, 13)):
        pygame.draw.circle(canvas, "#FFE98A", (100 + x * scale, 180 - y * scale), radius * scale)

def draw_puff_shroom(canvas):
    draw_mushroom(canvas, "#A66BD4", 0.62, look=(1, 0))
    for x, y, radius in ((68, 114, 9), (102, 100, 10), (134, 114, 9)):
        pygame.draw.circle(canvas, "#DDBDF2", (x, y), radius)

# The fumes come out of the pipe on its right side
def draw_fume_shroom(canvas):
    pygame.draw.polygon(canvas, "#7A3FA8", [(118, 122), (172, 104), (172, 156), (118, 148)])
    pygame.draw.ellipse(canvas, "#D9BDF0", (160, 102, 26, 56))
    draw_mushroom(canvas, "#7A3FA8", 0.95, look=(1, 0))
    for x, y, radius in ((48, 82, 13), (92, 54, 16), (144, 72, 14)):
        pygame.draw.circle(canvas, "#C79BE8", (x, y), radius)

# A golden bean with a small sun on its sprout
def draw_sun_bean(canvas):
    pygame.draw.line(canvas, LEAF, (112, 70), (142, 44), 8)
    for i in range(8):
        pygame.draw.line(canvas, SUN_COLOUR, (146, 42), pygame.Vector2(146, 42) + pygame.Vector2(30, 0).rotate(i * 45), 7)
    pygame.draw.circle(canvas, SUN_COLOUR, (146, 42), 20)
    for x, y, radius in ((100, 88, 38), (80, 114, 40), (100, 138, 42)):
        pygame.draw.circle(canvas, "#F2A81D", (x, y), radius)
    pygame.draw.circle(canvas, "#FFD95C", (92, 74), 13)
    draw_eyes(canvas, (72, 112, 15), (104, 112, 15))

MODELS = {
    "sunshroom": draw_sun_shroom,
    "puffshroom": draw_puff_shroom,
    "fumeshroom": draw_fume_shroom,
    "sunbean": draw_sun_bean
}

def draw_spore(canvas):
    draw_ball(canvas, "#B77BE0", "#EBD5FA")

SHOTS = {
    "puffshroom": (draw_spore, 0.17, False)
}
