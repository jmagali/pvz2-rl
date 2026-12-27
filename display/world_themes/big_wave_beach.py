"""Big Wave Beach: sand with shells and starfish. renderer.py draws the water over it."""
import math
import pygame

TILES = "#F0DBA0", "#E4CB89"
STRIP = "#C99B5C"
DARK = "#CFB373"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 50, 1)
    x, y = tile.x + size * chance.uniform(0.2, 0.7), tile.y + size * chance.uniform(0.25, 0.8)
    for dy in (0.0, 0.08):
        pygame.draw.arc(surface, DARK, (x, y + size * dy, size * 0.22, size * 0.08), 0, math.pi, width)
    x, y, kind = tile.x + size * chance.uniform(0.2, 0.8), tile.y + size * chance.uniform(0.2, 0.8), chance.random()
    if kind < 0.12:
        points = [pygame.Vector2(0, -size * (0.09 if i % 2 == 0 else 0.04)).rotate(i * 36) + (x, y) for i in range(10)]
        pygame.draw.polygon(surface, "#E8794A", points)
    elif kind < 0.26:
        pygame.draw.circle(surface, "#F7F0E2", (x, y), size * 0.05, draw_top_left=True, draw_top_right=True)
        for dx in (-0.025, 0, 0.025):
            pygame.draw.line(surface, "#D9A08A", (x, y), (x + size * dx, y - size * 0.045), width)

# Boards of a walkway along the beach
def decorate_strip(surface, box):
    for y in range(0, box.height, 24):
        pygame.draw.line(surface, "#9C713C", (0, y), (box.width, y), 2)
