"""What several elements look like."""
import math
import pygame
from simulation.pieces import TICK_SECONDS, ZOMBIE_WIDTH

# A small whirlwind around each zombie in a storm, in these colours
def draw_storm(screen, game, size, progress, left, colours):
    seconds = game.seconds - (1 - progress) * TICK_SECONDS
    for zombie in game.zombies:
        if zombie.storm is None:
            continue
        came_from = zombie.x if zombie.came_from is None else zombie.came_from
        x = left + (came_from + (zombie.x - came_from) * progress + ZOMBIE_WIDTH / 2) * size
        cloud = pygame.Surface((size * 2, size), pygame.SRCALPHA)
        for i in range(9):
            # Wide at the top and narrow at the bottom, and every ring swings around at its own moment
            width, y = size * (1.25 - i * 0.09), size * (0.08 + i * 0.1)
            middle = size + math.sin(seconds * 9 + i * 0.9) * size * 0.12
            pygame.draw.ellipse(cloud, (*pygame.Color(colours[i % len(colours)])[:3], 150), (middle - width / 2, y, width, size * 0.16))
        screen.blit(cloud, (x - size, zombie.row * size))
