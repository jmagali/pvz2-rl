"""Shield Zombie: a machine on his back makes the force field."""
import pygame
from display.zombie_models.shared import circle, dressed, line, rect

def visor(canvas, look):
    rect(canvas, "#5B4AA8", (64, 18, 68, 22), 10)
    line(canvas, "#6FE3F0", (124, 28), (150, 10), 6)

def draw(canvas, look):
    rect(canvas, "#5B4AA8", (122, 82, 38, 62), 9)
    circle(canvas, "#6FE3F0", (142, 112), 11)
    dressed(canvas, look, on_head=visor)
    circle(canvas, "#6FE3F0", (28, 102), 11)

# A bright curved wall over three rows
def force_field(screen, box, size, strength):
    wall = pygame.Surface((round(size * 0.5), box.height), pygame.SRCALPHA)
    pygame.draw.ellipse(wall, (110, 227, 240, 90), (0, 0, size, box.height))
    pygame.draw.ellipse(wall, (190, 250, 255, 230), (0, 0, size, box.height), max(size // 24, 2))
    screen.blit(wall, (box.left - size * 0.2, box.top))

EFFECTS = {"force_field": force_field}
