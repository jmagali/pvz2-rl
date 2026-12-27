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

# Flat and low, because other plants stand on it. They would hide half of its eyes, so it has none then.
def draw_lily_pad(canvas, covered=0):
    pygame.draw.ellipse(canvas, "#3E8E3A", (10, 126, 180, 62))
    pygame.draw.ellipse(canvas, "#62B548", (18, 128, 164, 50))
    for tip in ((34, 146), (62, 134), (138, 134), (28, 164)):
        pygame.draw.line(canvas, "#8ED06A", (100, 156), tip, 4)
    # The cut that lily pads have on one side
    pygame.draw.polygon(canvas, (0, 0, 0, 0), [(120, 150), (200, 126), (200, 152)])
    if not covered:
        draw_eyes(canvas, (80, 156, 13), (114, 156, 13))

# A bunch of seaweed that floats low in the water, with loose ends
def draw_tangle_kelp(canvas):
    for points in (
        [(66, 150), (40, 120), (50, 86), (30, 58)], [(88, 140), (78, 96), (92, 66), (78, 30)],
        [(114, 140), (126, 98), (110, 64), (128, 36)], [(136, 150), (162, 122), (150, 90), (172, 66)]
    ):
        for start, end in zip(points, points[1:]):
            pygame.draw.line(canvas, "#2F7A3C", start, end, 17)
        for point in points:
            pygame.draw.circle(canvas, "#2F7A3C", point, 9)
    pygame.draw.ellipse(canvas, "#3F9A4A", (38, 92, 124, 88))
    draw_eyes(canvas, (82, 126, 17), (120, 126, 17))

# "empty" is 1 while it reloads
def draw_banana_launcher(canvas, empty=0):
    for x, turn in ((52, -1), (148, 1)):
        pygame.draw.polygon(canvas, "#4E9A35", [(100, 184), (100 + turn * 18, 150), (x + turn * 14, 164)])
    pygame.draw.polygon(canvas, "#F2C93A", [(70, 178), (58, 120), (74, 62), (112, 26), (138, 40), (122, 88), (128, 132), (134, 178)])
    pygame.draw.polygon(canvas, "#FBE27A", [(78, 164), (70, 120), (84, 70), (108, 44), (92, 92), (92, 164)])
    pygame.draw.polygon(canvas, "#6B4A1E", [(106, 32), (120, 14), (142, 26), (138, 44)])
    if not empty:
        pygame.draw.circle(canvas, "#E8452A", (130, 24), 13)
    draw_eyes(canvas, (82, 112, 15), (114, 112, 15), look=(1, 0))

MODELS = {
    "bananalauncher": draw_banana_launcher,
    "bowlingbulb": draw_bowling_bulb,
    "guacodile": draw_guacodile,
    "lilypad": draw_lily_pad,
    "tanglekelp": draw_tangle_kelp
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

def draw_banana(canvas):
    pygame.draw.polygon(canvas, "#F2C93A", [(52, 44), (78, 60), (100, 118), (150, 148), (136, 166), (82, 146), (54, 96)])
    for x, y in ((52, 46), (146, 158)):
        pygame.draw.circle(canvas, "#6B4A1E", (x, y), 13)

SHOTS = {
    "bananalauncher": (draw_banana, 0.45, False),
    "bowlingbulb": (draw_bulb, 0.34, True),
    "guacodile": (draw_guacodile_shot, 1, False)
}
