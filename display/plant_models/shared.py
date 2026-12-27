"""Colours and shapes for the plants of more than one world. The canvas is always 200 x 200."""
import pygame

SUN_COLOUR = pygame.Color("#FFD42A")
LEAF = pygame.Color("#2F6B22")
PEA_GREEN = pygame.Color("#A4E34F")
BLACK = pygame.Color("#1B1B1B")
WHITE = pygame.Color("#FFFFFF")

# Cute eyes: mostly pupil, with a big and a small glint. Each eye is (x, y, radius).
# "look" moves the pupils, for example to the left with (-1, 0).
def draw_eyes(canvas, *eyes, look=(0, 0)):
    for x, y, radius in eyes:
        centre = pygame.Vector2(x, y)
        pygame.draw.circle(canvas, BLACK, centre, radius + 3)
        pygame.draw.circle(canvas, WHITE, centre, radius)
        pupil = centre + pygame.Vector2(look) * radius * 0.18
        pygame.draw.circle(canvas, BLACK, pupil, radius * 0.8)
        pygame.draw.circle(canvas, WHITE, pupil + pygame.Vector2(-0.28, -0.32) * radius, radius * 0.3)
        pygame.draw.circle(canvas, WHITE, pupil + pygame.Vector2(0.3, 0.32) * radius, radius * 0.14)

def draw_stem(canvas):
    pygame.draw.rect(canvas, LEAF, (94, 100, 12, 80))
    pygame.draw.ellipse(canvas, LEAF, (52, 158, 96, 24))

def draw_peashooter(canvas):
    draw_stem(canvas)
    pygame.draw.rect(canvas, PEA_GREEN, (100, 58, 74, 40))
    pygame.draw.rect(canvas, LEAF, (164, 52, 14, 52), border_radius=5)
    pygame.draw.circle(canvas, PEA_GREEN, (94, 78), 46)
    draw_eyes(canvas, (82, 66, 15), (116, 66, 15), look=(1, 0))

def draw_pea_head(canvas, centre, size, colour=PEA_GREEN):
    x, y = centre
    pygame.draw.rect(canvas, colour, (x, y - 18 * size, 74 * size, 38 * size))
    pygame.draw.rect(canvas, LEAF, (x + 66 * size, y - 25 * size, 14 * size, 52 * size), border_radius=4)
    pygame.draw.circle(canvas, colour, centre, 44 * size)
    draw_eyes(canvas, (x - 13 * size, y - 11 * size, 15 * size), (x + 19 * size, y - 11 * size, 15 * size), look=(1, 0))

def draw_flower_head(canvas, centre, size, petals=SUN_COLOUR, middle="#7A4A1C"):
    centre = pygame.Vector2(centre)
    for i in range(8):
        pygame.draw.circle(canvas, petals, centre + pygame.Vector2(42 * size, 0).rotate(i * 45), 20 * size)
    pygame.draw.circle(canvas, middle, centre, 34 * size)
    draw_eyes(canvas, (centre.x - 15 * size, centre.y - 3, 13 * size), (centre.x + 15 * size, centre.y - 3, 13 * size))

def draw_spikes(canvas, colour, height):
    for x in range(30, 171, 28):
        pygame.draw.polygon(canvas, colour, [(x - 13, 156), (x + 13, 156), (x, 156 - height)])

# The arm of a plant that throws things. It reaches back over the plant's head, with a ball of this colour in its basket.
def draw_pult_arm(canvas, colour):
    pygame.draw.line(canvas, LEAF, (104, 150), (40, 62), 12)
    pygame.draw.ellipse(canvas, "#8A5624", (12, 36, 58, 34))
    pygame.draw.circle(canvas, colour, (41, 38), 13)

# A mushroom with its face on the stalk. "cap" is a colour, and spots can be drawn over it afterwards.
# It stands on the ground at any size, and is about as big as other plants at size 1.
def draw_mushroom(canvas, cap, size=1, stalk="#EFE3C6", look=(0, 0)):
    x, ground = 100, 180
    pygame.draw.ellipse(canvas, cap, (x - 80 * size, ground - 156 * size, 160 * size, 100 * size))
    pygame.draw.rect(canvas, stalk, (x - 36 * size, ground - 92 * size, 72 * size, 92 * size), border_radius=round(28 * size))
    draw_eyes(canvas, (x - 16 * size, ground - 54 * size, 14 * size), (x + 16 * size, ground - 54 * size, 14 * size), look=look)

def draw_butter(canvas):
    pygame.draw.polygon(canvas, "#FFE88A", [(40, 120), (70, 70), (170, 70), (150, 120)])
    pygame.draw.rect(canvas, "#F7D34A", (40, 118, 110, 34))

# A round projectile, with a lighter spot
def draw_ball(canvas, colour, spot):
    pygame.draw.circle(canvas, colour, (100, 100), 88)
    pygame.draw.circle(canvas, spot, (72, 70), 26)

def draw_pea(canvas):
    draw_ball(canvas, PEA_GREEN, "#D3F59A")

# What plants shoot when their world has nothing for them in SHOTS
PEA = (draw_pea, 0.17, False)

# Used until a plant gets a drawing of its own, so it accepts a detail too
def draw_unknown_plant(canvas, detail=0):
    draw_stem(canvas)
    pygame.draw.circle(canvas, "#B05CC8", (100, 78), 46)
    draw_eyes(canvas, (84, 74, 15), (116, 74, 15))
