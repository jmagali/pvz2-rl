"""Drawings of the plants from Big Wave Beach."""
import pygame
from display.plant_models.shared import BLACK, draw_ball, draw_eyes

# The three bulbs of Bowling Bulb, from the weakest to the strongest
BULBS = (("#4FC3E8", "#BDEBFA"), ("#8E5BD0", "#D3B9F2"), ("#F0702C", "#FFC59B"))

# "thrown" is the number of the bulb it threw just now, or 0
def draw_bowling_bulb(canvas, thrown=0):
    for x, y in ((66, 34), (100, 18), (134, 34)):
        pygame.draw.line(canvas, "#4C9A3A", (100, 84), (x, y), 14)
    pygame.draw.circle(canvas, "#2FA58E", (100, 100), 50)
    pygame.draw.ellipse(canvas, "#7FD6C2", (66, 62, 34, 24))
    draw_eyes(canvas, (86, 96, 15), (118, 96, 15), look=(1, 0))
    for i, (x, y, radius) in enumerate(((44, 156, 22), (94, 156, 25), (150, 152, 30))):
        if i + 1 != thrown:
            pygame.draw.circle(canvas, BLACK, (x, y), radius + 5)
            pygame.draw.circle(canvas, BULBS[i][0], (x, y), radius)
            pygame.draw.circle(canvas, BULBS[i][1], (x - radius * 0.3, y - radius * 0.35), radius * 0.3)

# A crocodile with the belly and the stone of an avocado
def draw_guacodile(canvas):
    for x, y in ((40, 66), (32, 96), (34, 126)):
        pygame.draw.polygon(canvas, "#2F5E2A", [(x + 22, y - 18), (x + 22, y + 18), (x - 16, y - 8)])
    pygame.draw.ellipse(canvas, "#3F7D35", (40, 60, 108, 122))
    pygame.draw.ellipse(canvas, "#D6E58A", (66, 104, 76, 74))
    pygame.draw.circle(canvas, "#8A5A30", (106, 146), 20)
    pygame.draw.circle(canvas, "#B98A55", (100, 138), 6)
    pygame.draw.circle(canvas, "#3F7D35", (82, 62), 42)
    pygame.draw.rect(canvas, "#3F7D35", (84, 60, 100, 40), border_radius=18)
    pygame.draw.circle(canvas, "#24481F", (170, 72), 6)
    draw_eyes(canvas, (72, 48, 15), (106, 48, 15), look=(1, 0))

MODELS = {
    "bowlingbulb": draw_bowling_bulb,
    "guacodile": draw_guacodile
}

def draw_bulb(canvas, number=0):
    draw_ball(canvas, *BULBS[number])
    pygame.draw.circle(canvas, BLACK, (118, 118), 10)
    pygame.draw.circle(canvas, BLACK, (146, 100), 10)

# Its small shots, or Guacodile itself if "rushing" is 1. Both are drawn at the size of a tile.
def draw_guacodile_shot(canvas, rushing=0):
    if not rushing:
        pygame.draw.circle(canvas, "#8A5A30", (100, 100), 14)
        pygame.draw.circle(canvas, "#C79A63", (95, 95), 5)
        return
    pygame.draw.polygon(canvas, "#3F7D35", [(70, 122), (70, 172), (10, 134)])
    for x in (56, 86, 116):
        pygame.draw.polygon(canvas, "#2F5E2A", [(x - 16, 126), (x + 16, 126), (x - 8, 98)])
    for x in (66, 118):
        pygame.draw.line(canvas, "#2F5E2A", (x, 160), (x - 10, 182), 16)
    pygame.draw.ellipse(canvas, "#3F7D35", (44, 114, 100, 62))
    pygame.draw.ellipse(canvas, "#D6E58A", (58, 146, 72, 28))
    pygame.draw.rect(canvas, "#3F7D35", (112, 126, 78, 36), border_radius=16)
    pygame.draw.circle(canvas, "#24481F", (178, 136), 5)
    draw_eyes(canvas, (112, 118, 13), (138, 118, 13), look=(1, 0))

SHOTS = {
    "bowlingbulb": (draw_bulb, 0.34, True),
    "guacodile": (draw_guacodile_shot, 1, False)
}
