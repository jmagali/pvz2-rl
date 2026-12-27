"""Drawings of the plants from Wild West."""
import pygame
from display.plant_models.shared import LEAF, PEA_GREEN, draw_eyes, draw_pea_head, draw_pult_arm, draw_stem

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

# "more" is how many heads it has next to the first one. HEAD_GAP in plant_rules belongs to the 30 here.
def draw_pea_pod(canvas, more=0):
    height = 80 + 23 * more
    pygame.draw.rect(canvas, LEAF, (80, 130, 12, 50))
    pygame.draw.ellipse(canvas, LEAF, (42, 162, 92, 22))
    pygame.draw.ellipse(canvas, "#4F9A3A", (34, 97 - height // 2, 72, height))
    for i in range(more + 1):
        draw_pea_head(canvas, (92, round(97 + (i - more / 2) * 30)), (0.8, 0.6, 0.52, 0.48, 0.45)[more])

def draw_lightning_reed(canvas):
    for start, middle, tip in (((88, 176), (50, 120), (44, 62)), ((112, 176), (152, 124), (158, 76))):
        pygame.draw.lines(canvas, "#3C8C7A", False, [start, middle, tip], 10)
    for x, y in ((44, 52), (158, 66)):
        pygame.draw.ellipse(canvas, "#4C7FB8", (x - 13, y - 28, 26, 56))
    pygame.draw.rect(canvas, "#3C8C7A", (93, 120, 14, 60))
    pygame.draw.ellipse(canvas, "#3C8C7A", (52, 160, 96, 22))
    pygame.draw.rect(canvas, "#5B98D2", (62, 34, 76, 108), border_radius=38)
    pygame.draw.polygon(canvas, "#FFE45C", [(108, 16), (86, 44), (101, 44), (92, 66), (118, 36), (103, 36)])
    draw_eyes(canvas, (83, 92, 15), (117, 92, 15), look=(1, 0))

# A melon with stripes from top to bottom, inside this box
def draw_melon(canvas, box, rind, stripes):
    x, y, width, height = box
    pygame.draw.ellipse(canvas, rind, box)
    for part in (0.36, 0.72):
        stripe = pygame.Rect(0, 0, width * part, height)
        stripe.center = (x + width / 2, y + height / 2)
        pygame.draw.ellipse(canvas, stripes, stripe, 7)
    pygame.draw.line(canvas, stripes, (x + width / 2, y + 3), (x + width / 2, y + height - 4), 7)

def draw_melon_pult(canvas):
    draw_pult_arm(canvas, "#6DB53C")
    pygame.draw.ellipse(canvas, LEAF, (42, 158, 132, 24))
    draw_melon(canvas, (48, 66, 128, 108), "#7CC246", "#3D7F2C")
    draw_eyes(canvas, (100, 108, 16), (136, 108, 16), look=(1, 0))

def draw_tallnut(canvas):
    pygame.draw.rect(canvas, "#96592A", (40, 14, 120, 170), border_radius=54)
    pygame.draw.rect(canvas, "#B87A40", (56, 28, 44, 116), border_radius=22)
    pygame.draw.line(canvas, "#7A4520", (134, 34), (144, 70), 6)
    pygame.draw.line(canvas, "#7A4520", (126, 150), (142, 128), 6)
    draw_eyes(canvas, (80, 82, 17), (120, 82, 17))
    pygame.draw.line(canvas, "#5E3416", (58, 56), (92, 64), 9)
    pygame.draw.line(canvas, "#5E3416", (142, 56), (108, 64), 9)

def draw_winter_melon(canvas):
    draw_pult_arm(canvas, "#CDEFFA")
    pygame.draw.ellipse(canvas, "#3F7F94", (42, 158, 132, 24))
    draw_melon(canvas, (48, 66, 128, 108), "#A8DDF0", "#3E8FB5")
    # Snow on top, with icicles
    pygame.draw.polygon(canvas, "#FFFFFF", [(62, 92), (82, 70), (112, 60), (142, 70), (162, 92), (150, 88), (143, 104), (134, 84), (118, 82), (110, 100), (100, 82), (84, 86), (76, 106), (72, 88)])
    draw_eyes(canvas, (100, 118, 16), (136, 118, 16), look=(1, 0))

MODELS = {
    "splitpea": draw_split_pea,
    "chilibean": draw_chili_bean,
    "peapod": draw_pea_pod,
    "lightningreed": draw_lightning_reed,
    "melonpult": draw_melon_pult,
    "tallnut": draw_tallnut,
    "wintermelon": draw_winter_melon
}

def draw_melon_shot(canvas):
    draw_melon(canvas, (12, 34, 176, 132), "#7CC246", "#3D7F2C")

def draw_winter_melon_shot(canvas):
    draw_melon(canvas, (12, 34, 176, 132), "#A8DDF0", "#3E8FB5")

SHOTS = {
    "melonpult": (draw_melon_shot, 0.36, True),
    "wintermelon": (draw_winter_melon_shot, 0.36, True)
}
