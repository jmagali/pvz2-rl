"""Drawings of the plants from Far Future."""
import pygame
from display.plant_models.shared import LEAF, draw_ball, draw_eyes

# The laser comes out of its eyes, which glow red
def draw_laser_bean(canvas):
    pygame.draw.ellipse(canvas, LEAF, (50, 160, 96, 22))
    for x, y, radius in ((110, 62, 40), (92, 80, 40), (86, 100, 40), (92, 122, 40), (108, 138, 38)):
        pygame.draw.circle(canvas, "#A6CF42", (x, y), radius)
    pygame.draw.line(canvas, "#D9F08E", (62, 88), (62, 112), 9)
    pygame.draw.line(canvas, LEAF, (108, 28), (92, 18), 9)
    for x in (104, 140):
        pygame.draw.circle(canvas, "#E8452A", (x, 74), 25)
    draw_eyes(canvas, (104, 74, 14), (140, 74, 14), look=(1, 0))

# "empty" is 1 while it charges its shot
def draw_citron(canvas, empty=0):
    pygame.draw.ellipse(canvas, LEAF, (38, 158, 116, 24))
    pygame.draw.circle(canvas, "#F28A1C", (94, 104), 66)
    pygame.draw.circle(canvas, "#F9B04A", (70, 70), 15)
    pygame.draw.line(canvas, LEAF, (94, 42), (94, 24), 10)
    pygame.draw.ellipse(canvas, "#4E9A35", (94, 14, 52, 24))
    # Its shot, or only a spark of it
    pygame.draw.circle(canvas, "#9C4F10", (150, 82), 30)
    if empty:
        pygame.draw.circle(canvas, "#3FB7C9", (152, 82), 9)
    else:
        pygame.draw.circle(canvas, "#3FD0E0", (154, 82), 27)
        pygame.draw.circle(canvas, "#D9FBFF", (154, 82), 14)
    draw_eyes(canvas, (64, 90, 16), (100, 90, 16), look=(1, 0))

# A nut made of light, which gets paler while it is "damaged"
def draw_infi_nut(canvas, damaged=0):
    pygame.draw.polygon(canvas, "#59636E", [(44, 184), (58, 160), (142, 160), (156, 184)])
    pygame.draw.ellipse(canvas, "#8FF2FF", (60, 152, 80, 18))
    pygame.draw.ellipse(canvas, "#A9D9E8" if damaged else "#35B5E0", (46, 16, 108, 142))
    pygame.draw.ellipse(canvas, "#C9ECF5" if damaged else "#7ADCF5", (60, 30, 42, 84))
    for y in range(36, 150, 20):
        half = 50 * (1 - ((y - 87) / 71) ** 2) ** 0.5
        pygame.draw.line(canvas, "#8CC3D6" if damaged else "#1F8FC0", (100 - half, y), (100 + half, y), 3)
    draw_eyes(canvas, (80, 78, 17), (120, 78, 17))

# A blade of grass that holds up a big lens
def draw_magnifying_grass(canvas, empty=0):
    for end, width in (((60, 120), 13), ((136, 126), 13), ((84, 104), 11)):
        pygame.draw.line(canvas, LEAF, (100, 180), end, width)
    pygame.draw.line(canvas, "#6DBB3C", (100, 182), (104, 116), 17)
    pygame.draw.circle(canvas, "#4C7F2A", (106, 74), 57)
    pygame.draw.circle(canvas, "#C9B2F0" if empty else "#B7ECFA", (106, 74), 45)
    pygame.draw.arc(canvas, "#FFFFFF", (72, 40, 68, 68), 1.8, 2.9, 7)
    draw_eyes(canvas, (92, 78, 15), (126, 78, 15), look=(1, 0))

def draw_blover(canvas):
    pygame.draw.line(canvas, LEAF, (100, 182), (100, 110), 12)
    pygame.draw.ellipse(canvas, LEAF, (100, 160, 48, 18))
    for x, y in ((62, 60), (138, 60), (58, 106), (142, 106)):
        pygame.draw.circle(canvas, "#4FA83A", (x, y), 35)
        pygame.draw.circle(canvas, "#7CCB55", (x, y), 24)
    pygame.draw.circle(canvas, "#7CCB55", (100, 88), 42)
    draw_eyes(canvas, (84, 84, 15), (116, 84, 15), look=(1, 0))

def draw_em_peach(canvas):
    pygame.draw.ellipse(canvas, "#4E9A35", (98, 26, 56, 26))
    pygame.draw.line(canvas, "#6B4A1E", (100, 52), (94, 26), 9)
    pygame.draw.circle(canvas, "#F79A4B", (100, 112), 66)
    pygame.draw.circle(canvas, "#FBC08A", (76, 82), 18)
    pygame.draw.line(canvas, "#D9702A", (100, 48), (108, 84), 6)
    # A glowing ring around its middle
    pygame.draw.arc(canvas, "#3E7BD6", (30, 112, 140, 44), 3.2, 6.2, 12)
    pygame.draw.arc(canvas, "#A9ECFF", (32, 114, 136, 40), 3.2, 6.2, 5)
    draw_eyes(canvas, (80, 104, 16), (120, 104, 16))

def draw_tile_turnip(canvas):
    for x, top in ((62, 34), (100, 14), (138, 34)):
        pygame.draw.polygon(canvas, "#4FA83A", [(x - 15, top + 24), (x, top), (x + 15, top + 24), (104, 80), (96, 80)])
    pygame.draw.polygon(canvas, "#F3E3F7", [(40, 120), (160, 120), (104, 188), (96, 188)])
    pygame.draw.ellipse(canvas, "#B565E8", (34, 66, 132, 84))
    pygame.draw.ellipse(canvas, "#D49CF5", (50, 76, 40, 24))
    draw_eyes(canvas, (80, 112, 16), (120, 112, 16))

MODELS = {
    "laserbean": draw_laser_bean,
    "citron": draw_citron,
    "infinut": draw_infi_nut,
    "blover": draw_blover,
    "empeach": draw_em_peach,
    "tileturnip": draw_tile_turnip,
    "magnifyinggrass": draw_magnifying_grass
}

def draw_plasma(canvas):
    draw_ball(canvas, "#3FD0E0", "#8CEBF5")
    pygame.draw.circle(canvas, "#D9FBFF", (108, 104), 44)

RAINBOW = "#F0503C", "#F6A93B", "#F2E14B", "#5BD75B", "#4F9BEE", "#A45BE0"

def draw_bolt(canvas):
    for i, colour in enumerate(RAINBOW):
        pygame.draw.line(canvas, colour, (24, 62 + i * 15), (172, 62 + i * 15), 16)
    pygame.draw.circle(canvas, "#FFFFFF", (164, 100), 30)

SHOTS = {
    "citron": (draw_plasma, 0.34, False),
    "magnifyinggrass": (draw_bolt, 0.42, False)
}
