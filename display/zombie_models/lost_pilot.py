"""Lost Pilot Zombie: comes down on a parachute. The state says that he has landed."""
import pygame
from display.zombie_models.shared import circle, dressed, line, polygon, small

SIZE = 1.3
HOVER = 0.15

def cap(canvas, look):
    polygon(canvas, "#7A4A28", (62, 78), (62, 36), (98, 18), (134, 36), (136, 80), (124, 78), (124, 42), (74, 42), (72, 76))
    for x in (82, 110):
        circle(canvas, "#A9D8F2", (x, 28), 12)

def jacket(canvas, look):
    polygon(canvas, "#7A4A28", (72, 86), (90, 86), (92, 146), (72, 146))
    polygon(canvas, "#7A4A28", (128, 86), (108, 86), (106, 146), (128, 146))
    line(canvas, "#F4F0E2", (80, 88), (118, 88), 11)

def draw(canvas, look):
    if not look.state:
        for x in (18, 182):
            pygame.draw.line(canvas, "#F4F0E2", (100, 110), (x, 58), 4)
        polygon(canvas, "#E4572E", (6, 62), (22, 22), (62, 0), (138, 0), (178, 22), (194, 62), (148, 48), (100, 62), (52, 48))
        polygon(canvas, "#F4F0E2", (52, 48), (76, 0), (124, 0), (148, 48), (100, 62))
    small(canvas, lambda whole, look: dressed(whole, look, dress=jacket, hat=cap, arms="reach" if look.state else "up"), look, 0.77)
