"""Deep Sea Gargantuar: covered in seaweed, and hits with an anchor."""
import pygame
from display.zombie_models.shared import METAL_DARK, circle, gargantuar, imp, line, pole, polygon, rect

SIZE = 1.45

def seaweed(canvas, look):
    rect(canvas, "#2F7F9C", (48, 118, 108, 34), 14)
    for start, end in (((60, 66), (92, 122)), ((132, 62), (116, 116))):
        line(canvas, "#3E8F4A", start, end, 11)
    circle(canvas, "#F48FBF", (140, 106), 10)

def shell(canvas, look):
    polygon(canvas, "#F2A07B", (62, 32), (68, 10), (88, 4), (106, 12), (110, 32))

def anchor(canvas, lifted):
    def end(canvas, place):
        x, y = place[0] + 6, place[1] - 4
        pygame.draw.arc(canvas, METAL_DARK, (x - 30, y - 38, 60, 52), 3.3, 6.1, 13)
    pole(canvas, lifted, METAL_DARK, 13, end)

def draw(canvas, look):
    gargantuar(canvas, look, dress=seaweed, hat=shell, weapon=anchor, back=imp)
