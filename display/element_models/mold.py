import pygame
from display.plant_models.shared import draw_eyes

NAME = "Mind the mold!"
ABOUT = "Nothing can be planted on Dave's mold colonies."

def draw_mold(canvas):
    for x, y, radius in ((60, 130, 36), (138, 134, 38), (98, 142, 42), (74, 92, 34), (126, 94, 36), (100, 76, 34)):
        pygame.draw.circle(canvas, "#3E5A22", (x, y), radius + 5)
    for x, y, radius in ((60, 130, 36), (138, 134, 38), (98, 142, 42), (74, 92, 34), (126, 94, 36), (100, 76, 34)):
        pygame.draw.circle(canvas, "#7FA83A", (x, y), radius)
    for x, y, radius in ((56, 146, 9), (150, 116, 8), (112, 160, 10), (100, 60, 7)):
        pygame.draw.circle(canvas, "#A9CC5E", (x, y), radius)
    draw_eyes(canvas, (80, 108, 15), (120, 108, 15))

TILES = {"mold": draw_mold}
