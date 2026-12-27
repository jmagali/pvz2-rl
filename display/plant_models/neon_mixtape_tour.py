"""Drawings of the plants from Neon Mixtape Tour."""
import pygame
from display.plant_models.shared import draw_eyes, draw_mushroom

def draw_phat_beet(canvas):
    for x, tip in ((74, 34), (100, 16), (126, 34)):
        pygame.draw.ellipse(canvas, "#4F9A3C", (x - 17, tip, 34, 66))
        pygame.draw.line(canvas, "#D6457F", (100, 88), (x, tip + 14), 6)
    pygame.draw.polygon(canvas, "#8E1F55", [(76, 160), (124, 160), (100, 190)])
    pygame.draw.ellipse(canvas, "#8E1F55", (30, 72, 140, 104))
    pygame.draw.ellipse(canvas, "#B8437C", (48, 82, 40, 22))
    draw_eyes(canvas, (78, 114, 17), (122, 114, 17))

# "hidden" is 1 while it waits below the ground for zombies to pass
def draw_celery_stalker(canvas, hidden=0):
    down = 78 if hidden else 0
    for x, y in ((62, 46), (84, 31), (112, 30), (138, 44)):
        pygame.draw.circle(canvas, "#3F8F3A", (x, y + down), 19)
    for x, height in ((58, 58), (142, 58), (79, 44), (121, 44), (100, 50)):
        pygame.draw.rect(canvas, "#A9D86E", (x - 13, height + down, 26, 176 - height - down), border_radius=10)
        pygame.draw.line(canvas, "#7DB548", (x, height + down + 12), (x, 170), 4)
    draw_eyes(canvas, (82, 92 + down * 0.6, 16), (118, 92 + down * 0.6, 16), look=(-1, 0))
    if hidden:
        pygame.draw.ellipse(canvas, "#7A5230", (24, 154, 152, 34))

# A sprig that grows out of a sundial
def draw_thyme_warp(canvas):
    pygame.draw.polygon(canvas, "#7F8790", [(66, 150), (134, 150), (148, 186), (52, 186)])
    pygame.draw.ellipse(canvas, "#B9C0C6", (20, 98, 160, 64))
    for angle in range(0, 360, 45):
        mark = pygame.Vector2(66, 0).rotate(angle)
        pygame.draw.circle(canvas, "#5C646C", (100 + mark.x, 130 + mark.y * 0.36), 5)
    pygame.draw.line(canvas, "#6E4A2A", (100, 128), (100, 30), 8)
    for y, width in ((106, 34), (84, 30), (62, 24), (40, 18)):
        for side in (-1, 1):
            pygame.draw.ellipse(canvas, "#6DA06A", (100 + side * width / 2 - width / 2, y - 10, width, 18))
    pygame.draw.circle(canvas, "#C9A3E0", (100, 26), 13)
    draw_eyes(canvas, (80, 124, 14), (120, 124, 14))

def draw_garlic(canvas):
    pygame.draw.polygon(canvas, "#DCE3B4", [(86, 70), (90, 16), (112, 22), (114, 70)])
    pygame.draw.ellipse(canvas, "#F3EEE2", (24, 74, 90, 104))
    pygame.draw.ellipse(canvas, "#F3EEE2", (86, 74, 90, 104))
    pygame.draw.ellipse(canvas, "#FFFBF1", (58, 54, 84, 128))
    for box in ((40, 88, 40, 84), (120, 88, 40, 84)):
        pygame.draw.arc(canvas, "#C39BC9", box, 1.7 if box[0] < 100 else -1.4, 4.5 if box[0] < 100 else 1.4, 5)
    for x in range(66, 140, 17):
        pygame.draw.line(canvas, "#A98F6A", (x, 180), (x + (x - 100) // 8, 188), 5)
    draw_eyes(canvas, (82, 116, 16), (118, 116, 16))

def draw_spore_shroom(canvas):
    draw_mushroom(canvas, "#D9843B")
    pygame.draw.ellipse(canvas, "#8C4A1E", (60, 30, 80, 30))
    for x, y in ((40, 74), (66, 84), (134, 84), (160, 74)):
        pygame.draw.circle(canvas, "#F6D9A0", (x, y), 9)
    for x, y, radius in ((82, 36, 10), (104, 26, 13), (124, 40, 9)):
        pygame.draw.circle(canvas, "#C6E07A", (x, y), radius)

def draw_intensive_carrot(canvas):
    for angle in (-34, 0, 34):
        tip = pygame.Vector2(0, -52).rotate(angle) + (100, 76)
        pygame.draw.line(canvas, "#4E9B3B", (100, 76), tip, 12)
        pygame.draw.circle(canvas, "#76C24F", tip, 14)
    pygame.draw.polygon(canvas, "#F08A2C", [(58, 82), (142, 82), (112, 184), (88, 184)])
    pygame.draw.ellipse(canvas, "#F08A2C", (56, 60, 88, 46))
    for start, end in (((66, 136), (90, 136)), ((114, 150), (128, 150)), ((92, 164), (106, 164))):
        pygame.draw.line(canvas, "#C9651A", start, end, 5)
    # A new heart-shaped leaf, for the plant it brings back
    pygame.draw.circle(canvas, "#FFF1D6", (134, 122), 21)
    for x in (128, 140):
        pygame.draw.circle(canvas, "#76C24F", (x, 118), 8)
    pygame.draw.polygon(canvas, "#76C24F", [(121, 121), (147, 121), (134, 136)])
    draw_eyes(canvas, (82, 98, 15), (116, 98, 15))

MODELS = {
    "phatbeet": draw_phat_beet,
    "celerystalker": draw_celery_stalker,
    "thymewarp": draw_thyme_warp,
    "garlic": draw_garlic,
    "sporeshroom": draw_spore_shroom,
    "intensivecarrot": draw_intensive_carrot
}

def draw_spore(canvas):
    for i in range(8):
        pygame.draw.circle(canvas, "#8FB244", pygame.Vector2(74, 0).rotate(i * 45) + (100, 100), 18)
    pygame.draw.circle(canvas, "#C6E07A", (100, 100), 66)

SHOTS = {
    "sporeshroom": (draw_spore, 0.24, True)
}
