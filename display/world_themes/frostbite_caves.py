"""Frostbite Caves: ice with cracks and frozen stones. The slider tiles don't exist in our game yet."""
import pygame

TILES = "#A9D3EA", "#8FC0DD"
STRIP = "#6D8CA3"
CRACK, SHINE = "#5F9BC2", "#F1FAFF"

def decorate(surface, tile, row, col, chance):
    size, width = tile.width, max(tile.width // 45, 1)
    pygame.draw.line(surface, SHINE, (tile.x + size * 0.12, tile.y + size * 0.3), (tile.x + size * 0.3, tile.y + size * 0.12), width * 2)
    pygame.draw.line(surface, SHINE, (tile.x + size * 0.14, tile.y + size * 0.42), (tile.x + size * 0.42, tile.y + size * 0.14), width)
    if chance.random() < 0.4:
        x, y = tile.x + size * chance.uniform(0.35, 0.6), tile.y + size * chance.uniform(0.45, 0.65)
        for dx, dy in ((0.2, 0.08), (-0.14, 0.14), (0.03, -0.16)):
            bend = x + size * dx, y + size * dy
            pygame.draw.lines(surface, CRACK, False, [(x, y), bend, (bend[0] + size * dy * 0.5, bend[1] + size * abs(dx) * 0.4)], width)

# Rock with icicles
def decorate_strip(surface, box):
    for y in range(0, box.height, 46):
        pygame.draw.polygon(surface, "#D6EEFA", [(box.width, y), (box.width, y + 34), (box.width - 30, y + 14)])
