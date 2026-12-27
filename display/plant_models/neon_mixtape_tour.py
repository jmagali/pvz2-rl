"""Drawings of the plants from Neon Mixtape Tour."""
import pygame
from display.plant_models.shared import draw_eyes

def draw_phat_beet(canvas):
    for x, tip in ((74, 34), (100, 16), (126, 34)):
        pygame.draw.ellipse(canvas, "#4F9A3C", (x - 17, tip, 34, 66))
        pygame.draw.line(canvas, "#D6457F", (100, 88), (x, tip + 14), 6)
    pygame.draw.polygon(canvas, "#8E1F55", [(76, 160), (124, 160), (100, 190)])
    pygame.draw.ellipse(canvas, "#8E1F55", (30, 72, 140, 104))
    pygame.draw.ellipse(canvas, "#B8437C", (48, 82, 40, 22))
    draw_eyes(canvas, (78, 114, 17), (122, 114, 17))

# "hidden" is 1 while it waits below the ground for zombies to pass
def draw_celery_stalker(canvas, hidden=0):
    down = 78 if hidden else 0
    for x, y in ((62, 46), (84, 31), (112, 30), (138, 44)):
        pygame.draw.circle(canvas, "#3F8F3A", (x, y + down), 19)
    for x, height in ((58, 58), (142, 58), (79, 44), (121, 44), (100, 50)):
        pygame.draw.rect(canvas, "#A9D86E", (x - 13, height + down, 26, 176 - height - down), border_radius=10)
        pygame.draw.line(canvas, "#7DB548", (x, height + down + 12), (x, 170), 4)
    draw_eyes(canvas, (82, 92 + down * 0.6, 16), (118, 92 + down * 0.6, 16), look=(-1, 0))
    if hidden:
        pygame.draw.ellipse(canvas, "#7A5230", (24, 154, 152, 34))

MODELS = {
    "phatbeet": draw_phat_beet,
    "celerystalker": draw_celery_stalker
}
