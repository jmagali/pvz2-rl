"""Modern Day: the front yard, with daisies and fallen leaves. The portals don't exist in our game yet."""
import pygame

TILES = "#8DB63A", "#6E9A2C"
STRIP = "#B9A77C"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 50, 1)
    for _ in range(2):
        x, y = tile.x + size * chance.uniform(0.1, 0.9), tile.y + size * chance.uniform(0.15, 0.9)
        for dx in (-0.03, 0, 0.03):
            pygame.draw.line(surface, "#55801F", (x, y), (x + size * dx, y - size * 0.07), width)
    if chance.random() < 0.25:
        x, y = tile.x + size * chance.uniform(0.2, 0.8), tile.y + size * chance.uniform(0.2, 0.8)
        for angle in range(0, 360, 72):
            pygame.draw.circle(surface, "#FFFFFF", pygame.Vector2(size * 0.028, 0).rotate(angle) + (x, y), size * 0.022)
        pygame.draw.circle(surface, "#F5C542", (x, y), size * 0.02)

# Paving stones
def decorate_strip(surface, box):
    for y in range(0, box.height, 64):
        pygame.draw.rect(surface, "#CDBE97", (8, y + 6, box.width - 16, 52), border_radius=8)
