"""Drawings of the plants from Modern Day."""
import pygame
from display.plant_models.shared import draw_eyes, draw_stem

def draw_moonflower(canvas):
    draw_stem(canvas)
    for angle in range(-90, 270, 60):
        tip = pygame.Vector2(44, 0).rotate(angle) + (100, 80)
        pygame.draw.circle(canvas, "#C7D3F7", tip, 27)
    pygame.draw.circle(canvas, "#3B4A8C", (100, 80), 40)
    # A crescent moon above its eyes
    pygame.draw.circle(canvas, "#FFF3B8", (100, 58), 13)
    pygame.draw.circle(canvas, "#3B4A8C", (106, 54), 11)
    draw_eyes(canvas, (84, 88, 14), (116, 88, 14))

MODELS = {
    "moonflower": draw_moonflower
}
