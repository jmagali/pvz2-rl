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

MODELS = {
    "bowlingbulb": draw_bowling_bulb
}

def draw_bulb(canvas, number=0):
    draw_ball(canvas, *BULBS[number])
    pygame.draw.circle(canvas, BLACK, (118, 118), 10)
    pygame.draw.circle(canvas, BLACK, (146, 100), 10)

SHOTS = {
    "bowlingbulb": (draw_bulb, 0.34, True)
}
