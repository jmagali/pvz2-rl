"""Drawings of the plants from Lost City."""
import pygame
from display.plant_models.shared import draw_eyes, draw_stem

# "place" is 0 on the left of the lawn, where it shoots most. It is half closed in the middle, and only a wall on the right.
def draw_red_stinger(canvas, place=0):
    draw_stem(canvas)
    middle = pygame.Vector2(98, 84)
    if place < 2:
        for angle in (180, 225, 270, 315, 0) if place else range(0, 360, 45):
            out = pygame.Vector2(1, 0).rotate(angle)
            side = out.rotate(90) * 20
            pygame.draw.polygon(canvas, "#C9242C", [middle + out * 20 + side, middle + out * 74, middle + out * 20 - side])
        pygame.draw.circle(canvas, "#E8474A", middle, 42)
        pygame.draw.circle(canvas, "#F9C74A" if place == 0 else "#E8474A", middle, 34)
    else:
        for x in (60, 136):
            pygame.draw.polygon(canvas, "#8F1620", [(98, 14), (x, 52), (x - 8 if x < 98 else x + 8, 120), (98, 146)])
        pygame.draw.polygon(canvas, "#C9242C", [(98, 18), (72, 60), (72, 118), (98, 142), (124, 118), (124, 60)])
    draw_eyes(canvas, (84, 84, 14), (114, 84, 14), look=(1, 0))

MODELS = {
    "redstinger": draw_red_stinger
}

# A pointed petal, flying to the right
def draw_petal(canvas):
    pygame.draw.polygon(canvas, "#C9242C", [(188, 100), (110, 140), (24, 122), (12, 100), (24, 78), (110, 60)])
    pygame.draw.line(canvas, "#F58A84", (40, 100), (150, 100), 12)

SHOTS = {
    "redstinger": (draw_petal, 0.26, False)
}
