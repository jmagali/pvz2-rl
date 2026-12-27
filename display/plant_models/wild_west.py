"""Drawings of the plants from Wild West."""
import pygame
from display.plant_models.shared import LEAF, PEA_GREEN, draw_eyes, draw_pea_head, draw_stem

# The second head looks to the left
def draw_split_pea(canvas):
    draw_stem(canvas)
    back = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    draw_pea_head(back, (142, 82), 0.58)
    canvas.blit(pygame.transform.flip(back, True, False), (0, 0))
    pygame.draw.rect(canvas, PEA_GREEN, (76, 74, 30, 30))
    draw_pea_head(canvas, (124, 76), 0.76)

def draw_chili_bean(canvas):
    for x, y, radius in ((90, 82, 44), (100, 108, 46), (112, 134, 46)):
        pygame.draw.circle(canvas, "#D22F27", (x, y), radius)
    pygame.draw.line(canvas, "#F2776A", (60, 82), (68, 116), 9)
    pygame.draw.line(canvas, LEAF, (86, 40), (106, 18), 11)
    pygame.draw.polygon(canvas, "#4E9A35", [(46, 62), (62, 38), (92, 30), (120, 44), (128, 66), (106, 56), (88, 70), (70, 54)])
    draw_eyes(canvas, (84, 96, 16), (120, 96, 16))

MODELS = {
    "splitpea": draw_split_pea,
    "chilibean": draw_chili_bean
}
