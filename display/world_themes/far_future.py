"""Far Future: metal plates with glowing lines. The power tiles don't exist in our game yet."""
import pygame

TILES = "#7E93AE", "#6C819D"
STRIP = "#3B4A63"
EDGE, GLOW, BOLT = "#55687F", "#7FE6F2", "#4D5E75"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 45, 1)
    pygame.draw.rect(surface, EDGE, tile, width)
    pygame.draw.rect(surface, "#8FA4BE" if (row + col) % 2 == 0 else "#7A8FAB", tile.inflate(-size // 5, -size // 5), width, border_radius=max(size // 12, 1))
    for x in (0.1, 0.9):
        for y in (0.1, 0.9):
            pygame.draw.circle(surface, BOLT, (tile.x + size * x, tile.y + size * y), max(size * 0.02, 1))
    if chance.random() < 0.3:
        y = tile.y + size * chance.choice((0.35, 0.5, 0.65))
        pygame.draw.line(surface, GLOW, (tile.x + size * 0.3, y), (tile.x + size * 0.55, y), width)
        pygame.draw.line(surface, GLOW, (tile.x + size * 0.55, y), (tile.x + size * 0.7, y + size * 0.1), width)
        pygame.draw.circle(surface, GLOW, (tile.x + size * 0.7, y + size * 0.1), max(size * 0.025, 1))

def decorate_strip(surface, box):
    pygame.draw.rect(surface, GLOW, (box.width - 8, 0, 3, box.height))
    for y in range(0, box.height, 60):
        pygame.draw.line(surface, "#2B374C", (0, y), (box.width, y), 2)
