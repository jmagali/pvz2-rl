"""Drawings of the plants from Player's House."""
import pygame
from display.plant_models.shared import draw_eyes, draw_flower_head, draw_peashooter, draw_stem

def draw_sunflower(canvas):
    draw_stem(canvas)
    draw_flower_head(canvas, (100, 78), 1)

def draw_wallnut(canvas):
    pygame.draw.ellipse(canvas, "#A5652A", (44, 28, 112, 152))
    pygame.draw.ellipse(canvas, "#C08345", (60, 44, 44, 92))
    draw_eyes(canvas, (80, 88, 17), (120, 88, 17))

MODELS = {
    "peashooter": draw_peashooter,
    "sunflower": draw_sunflower,
    "wallnut": draw_wallnut
}
