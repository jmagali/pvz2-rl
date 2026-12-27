"""Jurassic Marsh: muddy grass with ferns, puddles and footprints of dinosaurs."""
import math
import pygame

TILES = "#86A544", "#738F39"
STRIP = "#5E5A34"
MUD, FERN, PUDDLE = "#6E6A3A", "#4B7A2E", "#6FA8A0"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 45, 1)
    x, y, kind = tile.x + size * chance.uniform(0.25, 0.7), tile.y + size * chance.uniform(0.3, 0.7), chance.random()
    if kind < 0.16:
        # A footprint with three toes
        pygame.draw.circle(surface, MUD, (x, y), size * 0.07)
        for angle in (-40, 0, 40):
            tip = pygame.Vector2(-size * 0.17, 0).rotate(angle) + (x, y)
            pygame.draw.line(surface, MUD, (x, y), tip, width * 3)
    elif kind < 0.4:
        for angle in (-60, -25, 10, 45):
            tip = pygame.Vector2(0, -size * 0.18).rotate(angle) + (x, y)
            pygame.draw.line(surface, FERN, (x, y), tip, width * 2)
    elif kind < 0.52:
        box = pygame.Rect(x - size * 0.15, y - size * 0.06, size * 0.32, size * 0.13)
        pygame.draw.ellipse(surface, MUD, box.inflate(size * 0.05, size * 0.04))
        pygame.draw.ellipse(surface, PUDDLE, box)
        pygame.draw.arc(surface, "#C6E6DE", box.inflate(-size * 0.1, -size * 0.04), 0, math.pi, width)

def decorate_strip(surface, box):
    for y in range(14, box.height, 52):
        pygame.draw.ellipse(surface, "#4A4727", (10, y, 46, 18))
