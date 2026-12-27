"""Drawings of the plants from Jurassic Marsh."""
import pygame
from display.plant_models.shared import draw_eyes, draw_mushroom

# A pod with bark on its back, between ferns
def draw_primal_peashooter(canvas):
    pygame.draw.rect(canvas, "#6B4A2B", (90, 104, 20, 76))
    for side in (-1, 1):
        for i in range(4):
            pygame.draw.ellipse(canvas, "#4C7A3A", (100 + side * (16 + i * 17) - 11, 142 + i * 6, 22, 28))
    pygame.draw.polygon(canvas, "#6FA08A", [(96, 48), (166, 60), (166, 100), (96, 118)])
    pygame.draw.ellipse(canvas, "#3D5E50", (152, 52, 30, 56))
    pygame.draw.ellipse(canvas, "#6FA08A", (38, 34, 104, 88))
    for x, y in ((56, 40), (78, 24), (104, 22)):
        pygame.draw.polygon(canvas, "#6B4A2B", [(x - 14, y + 16), (x + 14, y + 10), (x - 8, y - 12)])
    draw_eyes(canvas, (82, 72, 15), (116, 72, 15), look=(1, 0))

# A nut like a boulder, with a shell from long ago in it
def draw_primal_wallnut(canvas):
    pygame.draw.polygon(canvas, "#8A6F57", [(46, 44), (100, 20), (156, 46), (178, 112), (156, 180), (44, 180), (22, 112)])
    pygame.draw.polygon(canvas, "#A88B6F", [(56, 52), (100, 32), (122, 42), (84, 78), (40, 106)])
    pygame.draw.circle(canvas, "#E3D2AE", (104, 148), 24)
    for radius, start in ((18, 0), (12, 2), (6, 4)):
        pygame.draw.arc(canvas, "#8A6F57", (104 - radius, 148 - radius, 2 * radius, 2 * radius), start, start + 4.6, 4)
    draw_eyes(canvas, (78, 96, 18), (122, 96, 18))

def draw_perfume_shroom(canvas):
    draw_mushroom(canvas, "#E58FB4")
    pygame.draw.ellipse(canvas, "#F7C9DA", (48, 34, 54, 26))
    for x in range(36, 170, 32):
        pygame.draw.circle(canvas, "#8FD3C8", (x, 82), 9)
    # Its scent
    for x, y, radius in ((150, 28, 13), (170, 44, 9), (128, 18, 8)):
        pygame.draw.circle(canvas, "#D7C2F0", (x, y), radius)

def draw_primal_sunflower(canvas):
    pygame.draw.rect(canvas, "#6B4A2B", (91, 110, 18, 72))
    for side in (-1, 1):
        pygame.draw.polygon(canvas, "#4C7A3A", [(100, 180), (100 + side * 66, 146), (100 + side * 50, 184)])
    middle = pygame.Vector2(100, 78)
    for length, turn, colour in ((68, 18, "#D9622B"), (62, 0, "#F6B32E")):
        for angle in range(0, 360, 36):
            petal = [pygame.Vector2(length, 0), pygame.Vector2(30, -14), pygame.Vector2(30, 14)]
            pygame.draw.polygon(canvas, colour, [middle + point.rotate(angle + turn) for point in petal])
    pygame.draw.circle(canvas, "#5B3A22", middle, 38)
    draw_eyes(canvas, (84, 76, 14), (116, 76, 14))

# "asleep" is 1 until it is armed, while it is still mostly below the ground
def draw_primal_potato_mine(canvas, asleep=0):
    if asleep:
        pygame.draw.polygon(canvas, "#7FD0C0", [(100, 96), (114, 132), (86, 132)])
        pygame.draw.ellipse(canvas, "#B98A4E", (62, 122, 76, 56))
    else:
        for x, tip in ((60, (40, 50)), (100, (100, 24)), (140, (160, 50))):
            pygame.draw.polygon(canvas, "#7FD0C0", [(x - 18, 96), (x + 18, 96), tip])
        pygame.draw.ellipse(canvas, "#B98A4E", (26, 76, 148, 100))
        for x, y in ((50, 142), (148, 134), (100, 92)):
            pygame.draw.circle(canvas, "#8F6430", (x, y), 7)
        draw_eyes(canvas, (78, 120, 18), (122, 120, 18))
    pygame.draw.ellipse(canvas, "#6A4526", (20, 152, 160, 34))

MODELS = {
    "primalpeashooter": draw_primal_peashooter,
    "primalwallnut": draw_primal_wallnut,
    "perfumeshroom": draw_perfume_shroom,
    "primalsunflower": draw_primal_sunflower,
    "primalpotatomine": draw_primal_potato_mine
}

def draw_stone_pea(canvas):
    pygame.draw.polygon(canvas, "#7E9187", [(30, 60), (90, 14), (160, 36), (186, 110), (140, 180), (60, 176), (16, 120)])
    pygame.draw.polygon(canvas, "#A9BAB0", [(50, 70), (92, 36), (120, 56), (80, 96)])

# The dinosaur that comes for the scent
def draw_runner(canvas):
    pygame.draw.polygon(canvas, "#3FA7A0", [(76, 92), (10, 62), (70, 136)])
    for hip, foot in ((78, (50, 178)), (104, (140, 172))):
        pygame.draw.line(canvas, "#2F857F", (hip, 126), foot, 17)
        pygame.draw.line(canvas, "#2F857F", foot, (foot[0] + 20, foot[1]), 13)
    pygame.draw.ellipse(canvas, "#3FA7A0", (52, 78, 86, 66))
    pygame.draw.ellipse(canvas, "#F2D48A", (78, 104, 52, 36))
    pygame.draw.line(canvas, "#3FA7A0", (118, 98), (136, 58), 30)
    pygame.draw.ellipse(canvas, "#3FA7A0", (104, 20, 80, 56))
    for x, y in ((106, 26), (94, 50), (84, 76)):
        pygame.draw.circle(canvas, "#F08A5A", (x, y), 11)
    draw_eyes(canvas, (130, 42, 13), (158, 42, 13), look=(1, 0))

SHOTS = {
    "primalpeashooter": (draw_stone_pea, 0.24, True),
    "perfumeshroom": (draw_runner, 0.95, False)
}
