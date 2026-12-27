"""Drawings of the plants from Ancient Egypt."""
import pygame
from display.plant_models.shared import LEAF, draw_eyes, draw_flower_head, draw_peashooter, draw_stem

# A peashooter with a leaf at the back of its head and angry brows
def draw_repeater(canvas):
    pygame.draw.polygon(canvas, LEAF, [(60, 62), (14, 40), (30, 74), (12, 100), (60, 96)])
    draw_peashooter(canvas)
    pygame.draw.line(canvas, LEAF, (64, 42), (94, 54), 9)
    pygame.draw.line(canvas, LEAF, (134, 42), (104, 54), 9)

def draw_bloomerang(canvas):
    draw_stem(canvas)
    centre = pygame.Vector2(100, 90)
    for i in range(5):
        tip = centre + pygame.Vector2(66, 0).rotate(i * 72 - 90)
        pygame.draw.line(canvas, "#E8752A", centre, tip, 26)
        pygame.draw.circle(canvas, "#E8752A", tip, 13)
    pygame.draw.circle(canvas, "#F6C445", centre, 38)
    draw_eyes(canvas, (86, 88, 15), (118, 88, 15), look=(1, 0))

# "punch" is 1 while it hits something to the right, -1 to the left, and 0 while it waits
def draw_bonk_choy(canvas, punch=0):
    for x, angle in ((62, -28), (100, 0), (138, 28)):
        leaf = pygame.Vector2(0, -58).rotate(angle)
        pygame.draw.line(canvas, "#3F8F35", (100, 80), pygame.Vector2(100, 80) + leaf, 30)
        pygame.draw.circle(canvas, "#3F8F35", pygame.Vector2(100, 80) + leaf, 18)
    pygame.draw.ellipse(canvas, "#D9EDB5", (58, 62, 84, 118))
    for side in (-1, 1):
        fist = (100 + side * 78, 104) if side == punch else (100 + side * 54, 132)
        pygame.draw.line(canvas, "#A9CF7A", (100 + side * 34, 122), fist, 14)
        pygame.draw.circle(canvas, "#6DB04F", fist, 21)
    draw_eyes(canvas, (84, 98, 15), (116, 98, 15), look=(punch, 0))

def draw_iceberg_lettuce(canvas):
    for x, y, radius in ((62, 132, 34), (138, 132, 34), (74, 98, 32), (126, 98, 32), (100, 84, 30)):
        pygame.draw.circle(canvas, "#8FD3E8", (x, y), radius)
    pygame.draw.circle(canvas, "#CFF2FA", (100, 132), 42)
    draw_eyes(canvas, (84, 128, 15), (116, 128, 15))

def draw_twin_sunflower(canvas):
    pygame.draw.line(canvas, LEAF, (100, 170), (56, 84), 12)
    pygame.draw.line(canvas, LEAF, (100, 170), (146, 100), 12)
    pygame.draw.ellipse(canvas, LEAF, (52, 158, 96, 24))
    draw_flower_head(canvas, (56, 66), 0.75)
    draw_flower_head(canvas, (144, 92), 0.75)

MODELS = {
    "repeater": draw_repeater,
    "bloomerang": draw_bloomerang,
    "bonkchoy": draw_bonk_choy,
    "iceberglettuce": draw_iceberg_lettuce,
    "twinsunflower": draw_twin_sunflower
}

# What Bloomerang throws, in the colour of its petals
def draw_boomerang(canvas):
    pygame.draw.lines(canvas, "#E8752A", False, [(50, 30), (130, 100), (50, 170)], 44)
    for point in ((50, 30), (130, 100), (50, 170)):
        pygame.draw.circle(canvas, "#E8752A", point, 22)
    pygame.draw.lines(canvas, "#FFD08A", False, [(54, 42), (118, 100), (54, 158)], 10)

SHOTS = {
    "bloomerang": (draw_boomerang, 0.33, True)
}
