"""Wild West: dry desert ground with stones, tufts and cow skulls. The rails for minecarts don't exist in our game yet."""
import pygame

TILES = "#D99A5B", "#C98849"
STRIP = "#8C5A33"
DARK, STONE = "#A96C36", "#B9A58C"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 45, 1)
    x, y = tile.x + size * chance.uniform(0.15, 0.7), tile.y + size * chance.uniform(0.2, 0.75)
    kind = chance.random()
    if kind < 0.3:
        points = [(x, y), (x + size * 0.12, y + size * 0.05), (x + size * 0.17, y - size * 0.05), (x + size * 0.3, y)]
        pygame.draw.lines(surface, DARK, False, points, width)
        pygame.draw.line(surface, DARK, points[1], (x + size * 0.1, y + size * 0.16), width)
    elif kind < 0.5:
        for dx, radius in ((0, 0.04), (0.08, 0.025)):
            pygame.draw.circle(surface, STONE, (x + size * dx, y), size * radius)
    elif kind < 0.65:
        for dx in (-0.06, 0, 0.06):
            pygame.draw.line(surface, "#8E9440", (x, y), (x + size * dx, y - size * 0.1), width)
    elif kind < 0.7:
        pygame.draw.ellipse(surface, "#EFE3C6", (x, y, size * 0.12, size * 0.15))
        for side in (-1, 1):
            middle = x + size * 0.06
            pygame.draw.line(surface, "#EFE3C6", (middle, y + size * 0.03), (middle + side * size * 0.13, y - size * 0.03), width * 2)
            pygame.draw.circle(surface, DARK, (middle + side * size * 0.025, y + size * 0.06), size * 0.015)

# The boards of a saloon's porch
def decorate_strip(surface, box):
    for x in range(0, box.width, 18):
        pygame.draw.line(surface, "#6B4123", (x, 0), (x, box.height), 2)
