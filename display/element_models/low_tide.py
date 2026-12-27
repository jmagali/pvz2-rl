import pygame
from simulation.pieces import ZOMBIE_WIDTH

MESSAGE = "Low Tide!"
ABOUT = "At low tide, zombies come out of the wet sand."

# A puddle where they come up
def draw(screen, game, size, progress, left):
    for zombie in game.zombies:
        if zombie.rising:
            box = pygame.Rect(0, 0, round(size * 0.8), round(size * 0.24))
            box.center = left + (zombie.x + ZOMBIE_WIDTH / 2) * size, (zombie.row + 0.92) * size
            pygame.draw.ellipse(screen, "#6E9FB0", box)
