"""Glitter Zombie: on roller skates, in glittering clothes."""
import pygame
from display.zombie_models.shared import circle, dressed, polygon

def dress(canvas, look):
    polygon(canvas, "#FF8BD0", (74, 84), (124, 84), (142, 146), (58, 146))
    for i, (x, y) in enumerate(((84, 100), (110, 106), (92, 122), (120, 132), (74, 134))):
        circle(canvas, "#FFF2A8" if (i + look.pose // 4) % 2 else "#FFFFFF", (x, y), 5)

def hair(canvas, look):
    polygon(canvas, "#F6E36B", (60, 68), (62, 26), (98, 10), (134, 26), (150, 96), (126, 84), (122, 42), (76, 40))
    polygon(canvas, "#D9399F", (110, 20), (140, 4), (134, 32))

def draw(canvas, look):
    # She rolls instead of walking
    dressed(canvas, look._replace(pose=2, eating=False) if not look.eating else look, trousers="#6FE3F0", dress=dress, hat=hair)
    if not look.eating:
        for x in (72, 90, 112, 130):
            circle(canvas, "#D9399F", (x, 186), 7)

# A rainbow over the tiles behind her
def rainbow(screen, box, size, strength):
    band = pygame.Surface(box.size, pygame.SRCALPHA)
    for i, colour in enumerate(("#FF6B6B", "#FFB347", "#FFF27A", "#7BE08A", "#6FC3FF", "#C58BFF")):
        pygame.draw.rect(band, colour, (0, box.height * (0.2 + 0.1 * i), box.width, box.height * 0.1 + 1))
    band.set_alpha(80)
    screen.blit(band, box)

EFFECTS = {"rainbow": rainbow}
