"""Drawings of the plants from Player's House."""
import pygame
from display.plant_models.shared import draw_ball, draw_eyes, draw_flower_head, draw_peashooter, draw_pult_arm, draw_stem

def draw_sunflower(canvas):
    draw_stem(canvas)
    draw_flower_head(canvas, (100, 78), 1)

def draw_wallnut(canvas):
    pygame.draw.ellipse(canvas, "#A5652A", (44, 28, 112, 152))
    pygame.draw.ellipse(canvas, "#C08345", (60, 44, 44, 92))
    draw_eyes(canvas, (80, 88, 17), (120, 88, 17))

# "buried" is 1 until it is armed: then only its top looks out of the ground
def draw_potato_mine(canvas, buried=0):
    top = 96 if buried else 72
    pygame.draw.line(canvas, "#8A949C", (100, top + 10), (100, top - 30), 9)
    pygame.draw.circle(canvas, "#7A3B34" if buried else "#F0382C", (100, top - 36), 17)
    if not buried:
        pygame.draw.circle(canvas, "#FFB3A6", (94, top - 42), 6)
    pygame.draw.ellipse(canvas, "#D6A45C", (38, top, 124, 100))
    for x, y in ((58, 34), (136, 24), (146, 52)):
        pygame.draw.circle(canvas, "#B07F3C", (x, top + y), 5)
    draw_eyes(canvas, (82, top + 40, 15), (118, top + 40, 15))
    # Nothing of it shows below the ground
    canvas.fill((0, 0, 0, 0), (0, 170, 200, 30))
    for x, y, radius in ((38, 168, 15), (70, 165, 18), (102, 167, 16), (134, 164, 18), (164, 168, 15)):
        pygame.draw.circle(canvas, "#7A4E2A", (x, y), radius)

def draw_cabbage_pult(canvas):
    draw_pult_arm(canvas, "#9CCB4A")
    pygame.draw.ellipse(canvas, "#4F8F35", (46, 128, 124, 54))
    pygame.draw.circle(canvas, "#7DB944", (108, 112), 58)
    pygame.draw.ellipse(canvas, "#A9D765", (72, 60, 72, 104))
    for tip in ((66, 92), (150, 92), (62, 128), (154, 128)):
        pygame.draw.line(canvas, "#D2EDA0", (108, 164), tip, 5)
    draw_eyes(canvas, (94, 106, 15), (126, 106, 15), look=(1, 0))

MODELS = {
    "peashooter": draw_peashooter,
    "sunflower": draw_sunflower,
    "wallnut": draw_wallnut,
    "potatomine": draw_potato_mine,
    "cabbagepult": draw_cabbage_pult
}

def draw_cabbage(canvas):
    draw_ball(canvas, "#7DB944", "#B7E07A")
    for tip in ((30, 90), (96, 24), (168, 84)):
        pygame.draw.line(canvas, "#D2EDA0", (110, 170), tip, 10)

SHOTS = {
    "cabbagepult": (draw_cabbage, 0.3, True)
}
