"""Bug Zombie with a Buckethead Adventurer Zombie."""
import pygame
from display.zombie_models.shared import circle, ellipse, eye, line, ordinary, polygon

SIZE = 1.15
HOVER = 0.2

def draw(canvas, look):
    carried = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
    ordinary(carried, look, "buckethead")
    canvas.blit(pygame.transform.smoothscale(carried, (136, 136)), (32, 60))
    flap = round(16 * look.swing)
    for tip in ((176, 8 - flap / 2), (188, 28 - flap / 2)):
        polygon(canvas, "#D6F1FF", (110, 34), (134, 38), tip)
    ellipse(canvas, "#7C4FB0", (70, 26, 86, 34))
    circle(canvas, "#5F3A8C", (66, 42), 20)
    for x in (90, 130):
        line(canvas, "#5F3A8C", (x, 54), (x - 4, 80), 7)
    eye(canvas, 60, 38, 9)
