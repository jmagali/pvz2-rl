import math
import pygame
from simulation.pieces import TICK_SECONDS

# No ABOUT here, because the real game doesn't tell either that portals will come

def draw_portal(canvas):
    pygame.draw.ellipse(canvas, "#1D1440", (22, 8, 156, 184))

# The swirl in it turns
def draw(screen, game, size, progress, left):
    seconds = game.seconds - (1 - progress) * TICK_SECONDS
    for (row, col), tile in game.tiles.items():
        if tile.kind != "portal":
            continue
        middle = left + (col + 0.5) * size, (row + 0.5) * size
        for ring, colour in enumerate(("#6A3FD0", "#3F8FE8", "#7FE3F0", "#F2FDFF")):
            part = 1 - ring * 0.23
            points = [
                (middle[0] + math.cos(a / 12 * math.tau) * size * 0.38 * part * (1 + 0.1 * math.sin(a * 1.5 + seconds * 6 + ring)),
                 middle[1] + math.sin(a / 12 * math.tau) * size * 0.45 * part * (1 + 0.1 * math.sin(a * 1.5 + seconds * 6 + ring)))
                for a in range(12)
            ]
            pygame.draw.polygon(screen, colour, points)

TILES = {"portal": draw_portal}
