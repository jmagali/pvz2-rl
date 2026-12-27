"""Drawings of the plants from Lost City."""
import pygame
from display.plant_models.shared import LEAF, draw_ball, draw_eyes, draw_pult_arm, draw_stem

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

# An open fruit with its shiny black seeds, which it throws
def draw_akee(canvas):
    draw_pult_arm(canvas, "#2B2B33")
    for x, y in ((86, 50), (142, 50), (114, 38)):
        pygame.draw.circle(canvas, "#F6E3A1", (x, y + 8), 22)
        pygame.draw.circle(canvas, "#2B2B33", (x, y), 15)
    for x, y, radius in ((88, 118, 40), (142, 118, 40), (115, 136, 44)):
        pygame.draw.circle(canvas, "#F06A35", (x, y), radius)
    pygame.draw.ellipse(canvas, "#F9A06E", (62, 96, 16, 34))
    draw_eyes(canvas, (98, 112, 16), (134, 112, 16), look=(1, 0))

def draw_endurian(canvas):
    middle = pygame.Vector2(100, 108)
    for i in range(14):
        out = pygame.Vector2(1, 0).rotate(i * 360 / 14)
        side = out.rotate(90) * 15
        pygame.draw.polygon(canvas, "#E0D25A", [middle + out * 54 + side, middle + out * 88, middle + out * 54 - side])
    pygame.draw.line(canvas, "#6B4A2A", (100, 48), (106, 16), 13)
    pygame.draw.circle(canvas, "#9DB540", middle, 64)
    for x, y in ((62, 84), (100, 66), (138, 84), (60, 134), (100, 150), (140, 134)):
        pygame.draw.polygon(canvas, "#E0D25A", [(x - 10, y + 8), (x + 10, y + 8), (x, y - 12)])
    draw_eyes(canvas, (82, 108, 16), (118, 108, 16), look=(1, 0))

def draw_stallia(canvas):
    pygame.draw.ellipse(canvas, LEAF, (30, 150, 140, 32))
    for x, y, angle in ((48, 112, -62), (152, 112, 62), (66, 72, -32), (134, 72, 32), (100, 56, 0)):
        tip = pygame.Vector2(0, -44).rotate(angle)
        side = pygame.Vector2(24, 0).rotate(angle)
        middle = pygame.Vector2(x, y)
        pygame.draw.polygon(canvas, "#C64FA0", [middle + tip, middle + side, middle - tip * 1.2, middle - side])
    pygame.draw.circle(canvas, "#F2A6D8", (100, 122), 44)
    draw_eyes(canvas, (83, 120, 16), (117, 120, 16))

def draw_gold_leaf(canvas):
    pygame.draw.line(canvas, "#B9861B", (100, 130), (100, 186), 12)
    for x, y, radius in ((56, 110, 38), (144, 110, 38), (74, 70, 36), (126, 70, 36), (100, 44, 30), (100, 112, 48)):
        pygame.draw.circle(canvas, "#F2BE2E", (x, y), radius)
    for tip in ((100, 30), (50, 78), (150, 78), (44, 122), (156, 122)):
        pygame.draw.line(canvas, "#FFE99A", (100, 136), tip, 6)
    draw_eyes(canvas, (82, 102, 16), (118, 102, 16))

MODELS = {
    "redstinger": draw_red_stinger,
    "akee": draw_akee,
    "endurian": draw_endurian,
    "stallia": draw_stallia,
    "goldleaf": draw_gold_leaf
}

# A pointed petal, flying to the right
def draw_petal(canvas):
    pygame.draw.polygon(canvas, "#C9242C", [(188, 100), (110, 140), (24, 122), (12, 100), (24, 78), (110, 60)])
    pygame.draw.line(canvas, "#F58A84", (40, 100), (150, 100), 12)

def draw_akee_seed(canvas):
    draw_ball(canvas, "#3A3A46", "#FFFFFF")

SHOTS = {
    "redstinger": (draw_petal, 0.26, False),
    "akee": (draw_akee_seed, 0.26, False)
}

# The tile that Gold Leaf leaves behind
def draw_gold_tile(canvas):
    pygame.draw.rect(canvas, "#D9A520", (10, 10, 180, 180), border_radius=14)
    pygame.draw.rect(canvas, "#F2C53D", (24, 24, 152, 152), border_radius=10)
    pygame.draw.polygon(canvas, "#FFE58A", [(40, 116), (116, 40), (146, 40), (40, 146)])

GROUND = {
    "goldleaf": draw_gold_tile
}
