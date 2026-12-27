"""Pirate Seas: the deck of a wooden ship. The planks with water between them don't exist in our game yet."""
import pygame

TILES = "#B98550", "#A87443"
STRIP = "#6E4526"
GAP, NAIL = "#7F5430", "#5B3A1F"

# Four planks on each tile, with nails and the ends of some planks
def decorate(surface, tile, row, col, chance):
    size = tile.width
    for i in range(4):
        y = tile.y + round(size * i / 4)
        pygame.draw.line(surface, GAP, (tile.x, y), (tile.right, y), max(size // 50, 1))
        if chance.random() < 0.35:
            x = tile.x + round(size * chance.uniform(0.2, 0.8))
            pygame.draw.line(surface, GAP, (x, y), (x, y + size // 4), max(size // 50, 1))
            for side in (-1, 1):
                pygame.draw.circle(surface, NAIL, (x + side * size * 0.05, y + size * 0.125), max(size * 0.015, 1))
        elif chance.random() < 0.25:
            pygame.draw.ellipse(surface, GAP, (tile.x + size * chance.uniform(0.1, 0.7), y + size * 0.08, size * 0.14, size * 0.07), max(size // 60, 1))

# The rail of the ship
def decorate_strip(surface, box):
    pygame.draw.rect(surface, "#8A5A32", (box.width - 18, 0, 18, box.height))
    for y in range(20, box.height, 64):
        pygame.draw.rect(surface, "#55341B", (box.width - 26, y, 34, 14), border_radius=4)
