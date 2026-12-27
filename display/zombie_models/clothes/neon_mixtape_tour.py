"""Fans from the eighties: bright jackets, sweatbands and headphones."""
import pygame
from display.zombie_models.shared import BLACK, circle, polygon, rect

SUIT, TROUSERS = "#3FC3D6", "#7A3FA8"
FLAG = "#D9399F"

def dress(canvas, look):
    polygon(canvas, "#F5E663", (84, 84), (112, 84), (98, 116))
    polygon(canvas, "#D9399F", (72, 120), (128, 104), (128, 116), (72, 132))

def hat(canvas, look):
    polygon(canvas, "#D96A2B", (66, 38), (62, 14), (82, 22), (98, 4), (112, 22), (134, 14), (130, 40))
    rect(canvas, "#D9399F", (66, 34, 64, 10), 4)

def cone(canvas):
    polygon(canvas, "#F07A1A", (66, 38), (130, 38), (98, 7))
    polygon(canvas, "#F5E663", (78, 30), (118, 30), (113, 22), (83, 22))

def bucket(canvas):
    polygon(canvas, "#87919A", (64, 42), (132, 42), (122, 6), (74, 6))
    polygon(canvas, "#D9399F", (68, 30), (128, 22), (127, 14), (70, 22))

# A cassette
def flag(canvas, x, y):
    rect(canvas, "#F4F0E2", (x - 18, y - 12, 36, 25), 4)
    for side in (-1, 1):
        circle(canvas, BLACK, (x + 8 * side, y - 1), 5)
    pygame.draw.line(canvas, "#4FE3F0", (x - 12, y + 9), (x + 12, y + 9), 3)
