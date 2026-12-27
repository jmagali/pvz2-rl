"""Jurassic Rockpuncher: glowing rocks are tied to his hands."""
import pygame
from display.zombie_models.shared import circle, dressed, ellipse, polygon

SIZE = 1.2

def muscles(canvas, look):
    ellipse(canvas, "#A8BC8C", (54, 78, 92, 52))
    polygon(canvas, "#8C3B2A", (64, 122), (136, 122), (140, 156), (118, 146), (100, 162), (82, 146), (62, 156))

def hair(canvas, look):
    polygon(canvas, "#2B2B2B", (62, 48), (58, 18), (78, 26), (90, 6), (104, 22), (122, 8), (128, 28), (142, 26), (134, 52), (122, 36), (74, 36))

def draw(canvas, look):
    dressed(canvas, look, suit="#A8BC8C", dress=muscles, hat=hair)
    up = round(16 * look.swing) if look.eating else 0
    for x, y in ((30, 106 - up), (130, 126)):
        circle(canvas, "#5A5048", (x, y), 24)
        for start, end in (((x - 14, y - 6), (x, y + 2)), ((x, y + 2), (x + 13, y - 8)), ((x, y + 2), (x - 3, y + 15))):
            pygame.draw.line(canvas, "#FF8A2B", start, end, 5)
