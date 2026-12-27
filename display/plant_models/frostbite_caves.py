"""Drawings of the plants from Frostbite Caves."""
import math
import pygame
from display.plant_models.shared import LEAF, draw_ball, draw_eyes, draw_pult_arm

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

def draw_stunion(canvas):
    for tip in ((64, 26), (100, 14), (136, 26)):
        pygame.draw.line(canvas, "#6DB04F", (100, 84), tip, 13)
    pygame.draw.polygon(canvas, "#B98AD6", [(100, 50), (60, 104), (140, 104)])
    pygame.draw.ellipse(canvas, "#B98AD6", (34, 78, 132, 100))
    pygame.draw.ellipse(canvas, "#E6D2F2", (72, 80, 56, 98))
    for x in (46, 140):
        pygame.draw.arc(canvas, "#8E5BB5", (x, 92, 16, 72), 0.5 * math.pi if x < 100 else -0.5 * math.pi, 1.5 * math.pi if x < 100 else 0.5 * math.pi, 5)
    draw_eyes(canvas, (83, 122, 16), (117, 122, 16), look=(1, 0))

# It has a snout for every diagonal
def draw_rotobaga(canvas):
    middle = pygame.Vector2(100, 104)
    for angle in (45, 135, 225, 315):
        out = pygame.Vector2(1, 0).rotate(angle)
        pygame.draw.line(canvas, "#8E4BA8", middle, middle + out * 78, 34)
        pygame.draw.circle(canvas, LEAF, middle + out * 80, 24)
        pygame.draw.circle(canvas, "#1D4415", middle + out * 86, 13)
    for tip in ((82, 18), (118, 18)):
        pygame.draw.line(canvas, "#6DB04F", (100, 64), tip, 13)
    pygame.draw.circle(canvas, "#F2DFA6", middle, 54)
    pygame.draw.circle(canvas, "#A35CC0", middle, 54, draw_top_left=True, draw_top_right=True)
    pygame.draw.ellipse(canvas, "#A35CC0", (46, 88, 108, 34))
    draw_eyes(canvas, (82, 104, 16), (118, 104, 16))

# A baked potato that glows from the inside
def draw_hot_potato(canvas):
    for x, height in ((62, 34), (100, 16), (138, 34)):
        pygame.draw.lines(canvas, "#FFD65A", False, [(x, height + 34), (x - 9, height + 22), (x + 7, height + 12), (x, height)], 9)
    pygame.draw.ellipse(canvas, "#B5682E", (22, 64, 156, 114))
    pygame.draw.ellipse(canvas, "#D98A45", (36, 72, 104, 50))
    # Cracks with heat in them
    for points in ([(40, 142), (62, 152), (76, 144), (92, 160)], [(166, 100), (150, 112), (158, 128), (140, 146)]):
        pygame.draw.lines(canvas, "#F0562A", False, points, 12)
        pygame.draw.lines(canvas, "#FFC63B", False, points, 5)
    draw_eyes(canvas, (78, 112, 18), (120, 112, 18))

MODELS = {
    "pepperpult": draw_pepper_pult,
    "chardguard": draw_chard_guard,
    "stunion": draw_stunion,
    "rotobaga": draw_rotobaga,
    "hotpotato": draw_hot_potato
}

# It flies to the right, so its flames point to the left
def draw_burning_pepper(canvas):
    pygame.draw.polygon(canvas, "#F0562A", [(110, 26), (8, 60), (44, 86), (8, 116), (48, 130), (24, 160), (120, 176)])
    pygame.draw.circle(canvas, "#F7B23B", (122, 102), 70)
    pygame.draw.circle(canvas, "#D8302A", (132, 104), 48)

def draw_rotobaga_shot(canvas):
    draw_ball(canvas, "#A35CC0", "#E6D2F2")

SHOTS = {
    "pepperpult": (draw_burning_pepper, 0.32, False),
    "rotobaga": (draw_rotobaga_shot, 0.15, False)
}
