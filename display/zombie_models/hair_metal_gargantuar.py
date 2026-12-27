"""Hair Metal Gargantuar: with long hair and a guitar that he plays and hits with."""
import pygame
from display.zombie_models.shared import METAL, WOOD, circle, gargantuar, imp, pole, polygon

SIZE = 1.45

def vest(canvas, look):
    polygon(canvas, "#2B2B33", (48, 66), (82, 60), (86, 150), (54, 150))
    polygon(canvas, "#2B2B33", (156, 66), (118, 60), (116, 150), (150, 150))
    for y in (82, 104, 126):
        circle(canvas, METAL, (64, y), 5)
        circle(canvas, METAL, (138, y), 5)

def hair(canvas, look):
    polygon(canvas, "#F6D34B", (58, 46), (50, 16), (74, 20), (86, 2), (102, 18), (126, 8), (124, 34), (142, 92), (112, 78), (108, 38), (66, 36))

def guitar(canvas, lifted):
    def body(canvas, end):
        x, y = end[0] + 6, end[1] - 8
        polygon(canvas, "#D8362A", (x - 26, y + 18), (x - 8, y - 12), (x - 18, y - 32), (x + 12, y - 14), (x + 36, y - 6), (x + 14, y + 8), (x + 10, y + 32))
    pole(canvas, lifted, WOOD, 11, body)

def draw(canvas, look):
    gargantuar(canvas, look, suit="#6B4FA0", dress=vest, hat=hair, weapon=guitar, back=imp)

# A wave of sound that runs from his guitar to the plant
def guitar_wave(screen, box, size, strength):
    done = 1 - strength
    for i in range(4):
        x = box.right - (i / 4 + done / 2) % 1 * box.width
        ring = pygame.Rect(0, 0, size * 0.24, size * 0.7)
        ring.center = (x, box.centery)
        pygame.draw.ellipse(screen, "#FF6FC4", ring, max(size // 24, 2))

EFFECTS = {"guitar": guitar_wave}
