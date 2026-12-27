"""Ancient Egypt: sandstone slabs with cracks and a few hieroglyphs."""
import pygame

TILES = "#E6C67E", "#D6B067"
STRIP = "#B98F4E"
LINE, SHADE = "#BE9550", "#C9A259"

def decorate(surface, tile, row, col, chance):
    size = tile.width
    pygame.draw.rect(surface, SHADE, tile, max(size // 40, 1))
    kind = chance.random()
    x, y = tile.x + size * chance.uniform(0.25, 0.6), tile.y + size * chance.uniform(0.25, 0.6)
    width = max(size // 45, 1)
    if kind < 0.18:
        # An eye
        box = pygame.Rect(x, y, size * 0.26, size * 0.13)
        pygame.draw.ellipse(surface, LINE, box, width)
        pygame.draw.circle(surface, LINE, box.center, size * 0.035)
        pygame.draw.line(surface, LINE, (box.centerx, box.bottom), (box.centerx - size * 0.05, box.bottom + size * 0.09), width)
    elif kind < 0.34:
        # An ankh
        pygame.draw.ellipse(surface, LINE, (x, y, size * 0.1, size * 0.13), width)
        pygame.draw.line(surface, LINE, (x + size * 0.05, y + size * 0.13), (x + size * 0.05, y + size * 0.3), width)
        pygame.draw.line(surface, LINE, (x - size * 0.03, y + size * 0.17), (x + size * 0.13, y + size * 0.17), width)
    elif kind < 0.6:
        points = [(x, y), (x + size * 0.1, y + size * 0.08), (x + size * 0.08, y + size * 0.18), (x + size * 0.2, y + size * 0.26)]
        pygame.draw.lines(surface, LINE, False, points, width)

# Blocks of a wall
def decorate_strip(surface, box):
    for y in range(0, box.height, 40):
        pygame.draw.line(surface, "#8F6B37", (0, y), (box.width, y), 2)
        pygame.draw.line(surface, "#8F6B37", (24 if y // 40 % 2 else 48, y), (24 if y // 40 % 2 else 48, y + 40), 2)
