"""Turquoise Skull Zombie: holds a skull of blue stone that glows while it charges."""
import pygame
from display.zombie_models.shared import BLACK, GOLD, STOLEN_SUN, circle, dressed, ellipse, polygon, rect

STONE = "#2FC4B8"

def feathers(canvas, look):
    for x, tip in ((74, 58), (90, 84), (106, 112), (122, 138)):
        polygon(canvas, "#C4413A" if tip in (58, 112) else GOLD, (x - 8, 32), (x + 8, 32), (tip, 0))
    rect(canvas, STONE, (64, 28, 68, 11), 4)

def draw(canvas, look):
    dressed(canvas, look, hat=feathers)
    if look.state:
        circle(canvas, "#C9FFF8", (26, 88), 31)
    ellipse(canvas, STONE, (4, 64, 46, 40))
    rect(canvas, STONE, (14, 94, 26, 16), 4)
    for x in (17, 36):
        circle(canvas, "#FFF2A8" if look.state else BLACK, (x, 84), 6)

def turquoise_beam(screen, box, size, strength):
    for colour, width in (("#2FC4B8", 0.32), ("#8FF5EA", 0.2), ("#FFFFFF", 0.08)):
        height = max(round(size * width * strength), 2)
        pygame.draw.rect(screen, colour, (box.left, box.centery - height // 2, box.width, height), border_radius=height // 2)

EFFECTS = {"stolen_sun": STOLEN_SUN, "turquoise_beam": turquoise_beam}
