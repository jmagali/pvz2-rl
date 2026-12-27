"""Drawings of the plants from Jurassic Marsh."""
import pygame
from display.plant_models.shared import draw_eyes

# A pod with bark on its back, between ferns
def draw_primal_peashooter(canvas):
    pygame.draw.rect(canvas, "#6B4A2B", (90, 104, 20, 76))
    for side in (-1, 1):
        for i in range(4):
            pygame.draw.ellipse(canvas, "#4C7A3A", (100 + side * (16 + i * 17) - 11, 142 + i * 6, 22, 28))
    pygame.draw.polygon(canvas, "#6FA08A", [(96, 48), (166, 60), (166, 100), (96, 118)])
    pygame.draw.ellipse(canvas, "#3D5E50", (152, 52, 30, 56))
    pygame.draw.ellipse(canvas, "#6FA08A", (38, 34, 104, 88))
    for x, y in ((56, 40), (78, 24), (104, 22)):
        pygame.draw.polygon(canvas, "#6B4A2B", [(x - 14, y + 16), (x + 14, y + 10), (x - 8, y - 12)])
    draw_eyes(canvas, (82, 72, 15), (116, 72, 15), look=(1, 0))

# A nut like a boulder, with a shell from long ago in it
def draw_primal_wallnut(canvas):
    pygame.draw.polygon(canvas, "#8A6F57", [(46, 44), (100, 20), (156, 46), (178, 112), (156, 180), (44, 180), (22, 112)])
    pygame.draw.polygon(canvas, "#A88B6F", [(56, 52), (100, 32), (122, 42), (84, 78), (40, 106)])
    pygame.draw.circle(canvas, "#E3D2AE", (104, 148), 24)
    for radius, start in ((18, 0), (12, 2), (6, 4)):
        pygame.draw.arc(canvas, "#8A6F57", (104 - radius, 148 - radius, 2 * radius, 2 * radius), start, start + 4.6, 4)
    draw_eyes(canvas, (78, 96, 18), (122, 96, 18))

MODELS = {
    "primalpeashooter": draw_primal_peashooter,
    "primalwallnut": draw_primal_wallnut
}

def draw_stone_pea(canvas):
    pygame.draw.polygon(canvas, "#7E9187", [(30, 60), (90, 14), (160, 36), (186, 110), (140, 180), (60, 176), (16, 120)])
    pygame.draw.polygon(canvas, "#A9BAB0", [(50, 70), (92, 36), (120, 56), (80, 96)])

SHOTS = {
    "primalpeashooter": (draw_stone_pea, 0.24, True)
}
