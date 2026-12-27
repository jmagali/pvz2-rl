"""Bug Zombie: a big green bug that carries a zombie."""
import pygame
from display.zombie_models.shared import circle, ellipse, eye, line, ordinary, polygon

SIZE = 1.15
HOVER = 0.2

def draw(canvas, look, name="basic"):
    carried = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    ordinary(carried, look, name)
    canvas.blit(pygame.transform.smoothscale(carried, (142, 142)), (29, 54))
    flap = round(16 * look.swing)
    for tip in ((172, 12 - flap / 2), (182, 34 - flap / 2)):
        polygon(canvas, "#D6F1FF", (98, 34), (122, 38), tip)
    ellipse(canvas, "#4FA33A", (52, 26, 92, 36))
    circle(canvas, "#3C8230", (52, 40), 20)
    for x in (76, 116):
        line(canvas, "#3C8230", (x, 54), (x - 4, 76), 7)
    eye(canvas, 46, 36, 9)
