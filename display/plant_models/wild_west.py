"""Drawings of the plants from Wild West."""
import pygame
from display.plant_models.shared import PEA_GREEN, draw_pea_head, draw_stem

# The second head looks to the left
def draw_split_pea(canvas):
    draw_stem(canvas)
    back = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    draw_pea_head(back, (142, 82), 0.58)
    canvas.blit(pygame.transform.flip(back, True, False), (0, 0))
    pygame.draw.rect(canvas, PEA_GREEN, (76, 74, 30, 30))
    draw_pea_head(canvas, (124, 76), 0.76)

MODELS = {
    "splitpea": draw_split_pea
}
