"""Drawings of the plants from Pirate Seas."""
import math
import pygame
from display.plant_models.shared import BLACK, LEAF, SUN_COLOUR, draw_ball, draw_butter, draw_eyes, draw_pea_head, draw_pult_arm, draw_spikes, draw_stem

def draw_kernel_pult(canvas):
    draw_pult_arm(canvas, SUN_COLOUR)
    pygame.draw.ellipse(canvas, SUN_COLOUR, (66, 40, 80, 132))
    for y in range(66, 160, 22):
        pygame.draw.line(canvas, "#DDA31A", (76, y), (136, y), 4)
    pygame.draw.polygon(canvas, "#5FA83A", [(58, 96), (106, 182), (54, 178)])
    pygame.draw.polygon(canvas, "#5FA83A", [(154, 96), (106, 182), (158, 178)])
    draw_eyes(canvas, (92, 84, 15), (124, 84, 15), look=(1, 0))

def draw_snapdragon(canvas):
    draw_stem(canvas)
    for angle in (150, 185, 220, 255):
        pygame.draw.circle(canvas, "#C9302C", pygame.Vector2(88, 80) + pygame.Vector2(46, 0).rotate(angle), 20)
    pygame.draw.circle(canvas, "#F0652F", (88, 80), 46)
    pygame.draw.polygon(canvas, "#F0652F", [(100, 46), (182, 62), (176, 84), (100, 92)])
    pygame.draw.polygon(canvas, "#F7B23B", [(98, 94), (164, 100), (150, 120), (92, 124)])
    draw_eyes(canvas, (78, 66, 15), (112, 66, 15), look=(1, 0))

def draw_spikeweed(canvas):
    draw_spikes(canvas, "#C9D3A2", 46)
    pygame.draw.rect(canvas, "#5E8F3A", (16, 142, 168, 40), border_radius=18)
    draw_eyes(canvas, (84, 160, 13), (116, 160, 13))

# "asleep" is 1 while it recovers from throwing a zombie back
def draw_spring_bean(canvas, asleep=0):
    for y in (178, 164, 150):
        pygame.draw.ellipse(canvas, "#8A949C", (68, y - 8, 64, 14), 6)
    top = 92 if asleep else 70
    pygame.draw.ellipse(canvas, "#7CC24A", (52, top, 96, 146 - top + 6))
    if asleep:
        for x in (82, 118):
            pygame.draw.arc(canvas, BLACK, (x - 13, 104, 26, 20), math.pi, 2 * math.pi, 5)
    else:
        draw_eyes(canvas, (83, 102, 16), (117, 102, 16))

def draw_threepeater(canvas):
    for x, y in ((104, 38), (62, 82), (116, 112)):
        pygame.draw.line(canvas, LEAF, (96, 172), (x, y), 11)
    pygame.draw.ellipse(canvas, LEAF, (48, 160, 96, 24))
    for centre in ((104, 38), (62, 82), (116, 116)):
        draw_pea_head(canvas, centre, 0.68)

def draw_spikerock(canvas):
    draw_spikes(canvas, "#D5DADF", 70)
    pygame.draw.polygon(canvas, "#7B848C", [(10, 184), (20, 140), (60, 128), (140, 128), (180, 140), (190, 184)])
    draw_eyes(canvas, (82, 156, 15), (118, 156, 15))

def draw_cherry_bomb(canvas):
    pygame.draw.line(canvas, LEAF, (62, 110), (104, 34), 9)
    pygame.draw.line(canvas, LEAF, (140, 116), (104, 34), 9)
    pygame.draw.ellipse(canvas, LEAF, (100, 22, 58, 26))
    for x, y in ((60, 126), (142, 132)):
        pygame.draw.circle(canvas, "#D8242C", (x, y), 42)
        draw_eyes(canvas, (x - 14, y - 6, 13), (x + 14, y - 6, 13))

# "empty" is 1 while it reloads
def draw_coconut_cannon(canvas, empty=0):
    pygame.draw.ellipse(canvas, LEAF, (30, 150, 140, 34))
    pygame.draw.polygon(canvas, "#8A5A30", [(34, 84), (150, 66), (150, 146), (34, 150)])
    pygame.draw.circle(canvas, "#8A5A30", (46, 118), 36)
    pygame.draw.ellipse(canvas, "#5E3A1C", (132, 62, 40, 88))
    if not empty:
        pygame.draw.circle(canvas, "#B98A55", (156, 106), 24)
    draw_eyes(canvas, (62, 104, 15), (96, 104, 15), look=(1, 0))

MODELS = {
    "kernelpult": draw_kernel_pult,
    "snapdragon": draw_snapdragon,
    "spikeweed": draw_spikeweed,
    "springbean": draw_spring_bean,
    "threepeater": draw_threepeater,
    "spikerock": draw_spikerock,
    "cherrybomb": draw_cherry_bomb,
    "coconutcannon": draw_coconut_cannon
}

# Corn, or butter if "butter" is 1
def draw_kernel(canvas, butter=0):
    if butter:
        draw_butter(canvas)
    else:
        draw_ball(canvas, SUN_COLOUR, "#FFF0A8")

def draw_coconut(canvas):
    draw_ball(canvas, "#B98A55", "#D9B586")

SHOTS = {
    "kernelpult": (draw_kernel, 0.24, True),
    "coconutcannon": (draw_coconut, 0.32, False)
}
