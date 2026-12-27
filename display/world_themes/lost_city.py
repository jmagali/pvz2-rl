"""Lost City: old temple stones in the jungle. The gold tiles don't exist in our game yet, apart from Gold Leaf's."""
import pygame

TILES = "#A8AC7C", "#969A6B"
STRIP = "#4F6B3A"
CARVED, MOSS = "#7F845A", "#6E9440"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 45, 1)
    pygame.draw.rect(surface, CARVED, tile, width)
    # A square spiral carved into some of the stones
    if chance.random() < 0.3:
        points = [(0.25, 0.75), (0.25, 0.25), (0.75, 0.25), (0.75, 0.75), (0.42, 0.75), (0.42, 0.42), (0.6, 0.42), (0.6, 0.6)]
        pygame.draw.lines(surface, CARVED, False, [(tile.x + size * x, tile.y + size * y) for x, y in points], width)
    if chance.random() < 0.55:
        corner = chance.choice((tile.topleft, tile.topright, tile.bottomleft, tile.bottomright))
        for _ in range(4):
            place = corner[0] + size * chance.uniform(-0.2, 0.2), corner[1] + size * chance.uniform(-0.2, 0.2)
            pygame.draw.circle(surface, MOSS, place, size * chance.uniform(0.05, 0.11))

# Leaves of the jungle
def decorate_strip(surface, box):
    for y in range(-10, box.height, 34):
        for x, colour in ((8, "#3D5A2B"), (36, "#63853F"), (58, "#47662F")):
            pygame.draw.ellipse(surface, colour, (x - 14, y + x % 20, 40, 22))
