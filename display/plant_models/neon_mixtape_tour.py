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

# One of its hollow outer stalks, as a bent band with a light inside. The points go from the ground to the tip.
def draw_celery_stalk(canvas, outside, inside, tip):
    pygame.draw.polygon(canvas, "#3F9A1E", outside)
    pygame.draw.polygon(canvas, "#2A6B14", inside)
    pygame.draw.ellipse(canvas, "#D9F2A6", tip)
    pygame.draw.ellipse(canvas, "#2A6B14", pygame.Rect(tip).inflate(-14, -8))

# Two pale heads between two stalks. "hidden" is 1 while it waits below the ground for zombies to pass.
def draw_celery_stalker(canvas, hidden=0):
    if hidden:
        # Only the tops of the heads stick out
        pygame.draw.polygon(canvas, "#C9EE9A", [(58, 164), (56, 116), (76, 122), (104, 118), (96, 164)])
        pygame.draw.polygon(canvas, "#DDF5C0", [(90, 166), (92, 134), (104, 126), (112, 132), (124, 122), (134, 130), (146, 132), (148, 166)])
        draw_eyes(canvas, (66, 142, 9), (84, 142, 9), (108, 148, 10), (130, 148, 10), look=(-1, 0))
    else:
        draw_celery_stalk(
            canvas, [(92, 170), (54, 152), (24, 114), (14, 70), (38, 70), (46, 104), (66, 134), (100, 158)],
            [(90, 160), (62, 140), (40, 106), (32, 74), (38, 72), (47, 104), (67, 134), (96, 154)], (13, 60, 26, 16)
        )
        draw_celery_stalk(
            canvas, [(126, 170), (146, 124), (140, 78), (122, 28), (166, 14), (180, 54), (176, 104), (148, 166)],
            [(134, 160), (152, 122), (148, 76), (132, 34), (142, 30), (158, 76), (160, 122), (140, 160)], (118, 10, 50, 28)
        )
        # The tall head at the back, with a leaf that curls over
        pygame.draw.polygon(canvas, "#7CC93A", [(54, 90), (90, 90), (100, 166), (72, 166)])
        pygame.draw.polygon(canvas, "#C9EE9A", [(52, 106), (50, 52), (60, 34), (76, 34), (66, 46), (110, 54), (92, 84), (86, 112)])
        draw_eyes(canvas, (57, 80, 11), (76, 78, 12), look=(-1, 0))
        # The round one in front, with frayed hair
        pygame.draw.ellipse(canvas, "#7CC93A", (80, 100, 74, 72))
        pygame.draw.polygon(canvas, "#DDF5C0", [
            (84, 142), (76, 124), (84, 118), (82, 108), (98, 98), (104, 90), (110, 95), (120, 88), (130, 94), (136, 88), (146, 102), (152, 138)
        ])
        draw_eyes(canvas, (102, 134, 13), (131, 132, 13), look=(-1, 0))
        # Grumpy eyebrows
        for start, end in (((44, 64), (64, 71)), ((68, 70), (90, 60)), ((86, 116), (112, 124)), ((121, 124), (147, 114))):
            pygame.draw.line(canvas, "#2A6B14", start, end, 6)
    for x, y, width in ((50, 166, 34), (118, 166, 38), (74, 162, 34), (98, 170, 34), (66, 174, 38)):
        pygame.draw.ellipse(canvas, "#7A5230", (x, y, width, 18))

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
