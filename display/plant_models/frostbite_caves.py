"""Drawings of the plants from Frostbite Caves."""
import pygame
from display.plant_models.shared import LEAF, draw_eyes, draw_pult_arm

def draw_pepper_pult(canvas):
    draw_pult_arm(canvas, "#F7922E")
    pygame.draw.line(canvas, LEAF, (116, 62), (124, 26), 13)
    for x, y, radius in ((90, 100, 40), (134, 100, 40), (98, 140, 38), (126, 140, 38)):
        pygame.draw.circle(canvas, "#D8302A", (x, y), radius)
    pygame.draw.ellipse(canvas, "#F27A5E", (72, 72, 22, 34))
    draw_eyes(canvas, (100, 106, 15), (134, 106, 15), look=(1, 0))

# "used" is how many of its three leaves are gone
def draw_chard_guard(canvas, used=0):
    for x, y, angle in ((62, 66, -28), (138, 66, 28), (100, 54, 0))[used:]:
        tip = pygame.Vector2(x, y)
        up = pygame.Vector2(0, -1).rotate(angle)
        pygame.draw.line(canvas, "#D8304A", (100, 130), tip, 14)
        for step, radius in ((-22, 24), (4, 27), (24, 19)):
            pygame.draw.circle(canvas, "#3F8F35", tip + up * step, radius)
        pygame.draw.line(canvas, "#D8304A", tip - up * 24, tip + up * 30, 6)
    pygame.draw.rect(canvas, "#E0455C", (50, 92, 100, 88), border_radius=30)
    for x in (66, 134):
        pygame.draw.line(canvas, "#F2A0AC", (x, 150), (x, 168), 7)
    draw_eyes(canvas, (82, 122, 16), (118, 122, 16), look=(1, 0))

MODELS = {
    "pepperpult": draw_pepper_pult,
    "chardguard": draw_chard_guard
}

# It flies to the right, so its flames point to the left
def draw_burning_pepper(canvas):
    pygame.draw.polygon(canvas, "#F0562A", [(110, 26), (8, 60), (44, 86), (8, 116), (48, 130), (24, 160), (120, 176)])
    pygame.draw.circle(canvas, "#F7B23B", (122, 102), 70)
    pygame.draw.circle(canvas, "#D8302A", (132, 104), 48)

SHOTS = {
    "pepperpult": (draw_burning_pepper, 0.32, False)
}
