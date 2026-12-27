"""Dark Ages: the grass and cobbles of a castle yard. It is always night here."""
import pygame

TILES = "#7C9A5C", "#698750"
STRIP = "#6F7178"
STONE, EDGE = "#8F949A", "#5E6A50"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 50, 1)
    # Cobbles that the grass has grown over
    for _ in range(chance.choice((0, 0, 1, 2, 3))):
        box = pygame.Rect(0, 0, round(size * chance.uniform(0.16, 0.26)), round(size * chance.uniform(0.12, 0.18)))
        box.center = tile.x + size * chance.uniform(0.18, 0.82), tile.y + size * chance.uniform(0.18, 0.82)
        pygame.draw.rect(surface, STONE, box, border_radius=max(size // 16, 1))
        pygame.draw.rect(surface, EDGE, box, width, border_radius=max(size // 16, 1))
    for _ in range(2):
        x, y = tile.x + size * chance.uniform(0.1, 0.9), tile.y + size * chance.uniform(0.15, 0.9)
        for dx in (-0.03, 0.03):
            pygame.draw.line(surface, EDGE, (x, y), (x + size * dx, y - size * 0.07), width)

# The wall of the castle
def decorate_strip(surface, box):
    for i, y in enumerate(range(0, box.height, 32)):
        pygame.draw.line(surface, "#4E5057", (0, y), (box.width, y), 2)
        for x in range(12 if i % 2 else 34, box.width, 44):
            pygame.draw.line(surface, "#4E5057", (x, y), (x, y + 32), 2)
