"""Drawings of the plants that cost gems."""
import pygame
from display.plant_models.shared import draw_eyes

def draw_squash(canvas):
    pygame.draw.polygon(canvas, "#B9C43C", [(66, 58), (134, 58), (174, 146), (152, 182), (48, 182), (26, 146)])
    pygame.draw.circle(canvas, "#B9C43C", (100, 66), 36)
    pygame.draw.line(canvas, "#6B4A25", (100, 36), (118, 18), 16)
    pygame.draw.ellipse(canvas, "#6B4A25", (76, 28, 48, 18))
    for x in (24, 128):
        pygame.draw.ellipse(canvas, "#B9C43C", (x, 116, 48, 66))
    for start, end in (((78, 52), (54, 172)), ((122, 52), (146, 172))):
        pygame.draw.line(canvas, "#97A32C", start, end, 6)
    draw_eyes(canvas, (80, 104, 17), (122, 104, 17), look=(1, 0))
    pygame.draw.line(canvas, "#55631C", (56, 78), (94, 92), 10)
    pygame.draw.line(canvas, "#55631C", (146, 78), (108, 92), 10)

MODELS = {
    "squash": draw_squash
}
