"""Neon Mixtape Tour: a dance floor with neon lights. The jams change what zombies can do, see JAM_SPEEDS in game.py."""
import pygame

TILES = "#5A3F8C", "#48317A"
STRIP = "#241A45"
NEONS = "#FF5FD2", "#4FE3F0", "#F5E663", "#8CF56B"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 40, 1)
    pygame.draw.rect(surface, "#33225C", tile, width)
    colour, kind = chance.choice(NEONS), chance.random()
    x, y = tile.x + size * chance.uniform(0.25, 0.6), tile.y + size * chance.uniform(0.25, 0.6)
    if kind < 0.16:
        pygame.draw.polygon(surface, colour, [(x, y), (x + size * 0.18, y + size * 0.04), (x + size * 0.05, y + size * 0.18)], width)
    elif kind < 0.32:
        pygame.draw.lines(surface, colour, False, [(x + size * i * 0.06, y + size * (0.07 if i % 2 else 0)) for i in range(5)], width)
    elif kind < 0.42:
        pygame.draw.circle(surface, colour, (x + size * 0.08, y + size * 0.08), size * 0.08, width)
    else:
        pygame.draw.rect(surface, "#6C4FA3" if (row + col) % 2 == 0 else "#573D8F", tile.inflate(-size // 4, -size // 4), border_radius=max(size // 14, 1))

def decorate_strip(surface, box):
    for i, colour in enumerate(NEONS):
        pygame.draw.rect(surface, colour, (box.width - 6 - 9 * i, 0, 3, box.height))
