"""Drawings of the plants that cost gems."""
import pygame
from display.plant_models.shared import LEAF, draw_eyes, draw_mushroom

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

def draw_jalapeno(canvas):
    pygame.draw.line(canvas, LEAF, (112, 42), (134, 20), 13)
    pygame.draw.polygon(canvas, "#D8242C", [(66, 60), (146, 60), (146, 118), (120, 160), (72, 184), (46, 184), (62, 144)])
    pygame.draw.circle(canvas, "#D8242C", (106, 70), 40)
    pygame.draw.line(canvas, "#F0655C", (78, 122), (72, 152), 9)
    pygame.draw.ellipse(canvas, "#3F8F35", (70, 26, 74, 32))
    draw_eyes(canvas, (90, 86, 16), (126, 86, 16), look=(1, 0))
    pygame.draw.line(canvas, "#7D1218", (70, 62), (102, 74), 8)
    pygame.draw.line(canvas, "#7D1218", (144, 62), (114, 74), 8)

def draw_hypno_shroom(canvas):
    draw_mushroom(canvas, "#D36BD0", stalk="#F3E4EC")
    # A spiral on its cap
    points = [pygame.Vector2(100, 56) + pygame.Vector2(3 + i * 1.05, 0).rotate(i * 30) for i in range(26)]
    pygame.draw.lines(canvas, "#FFE36B", False, points, 7)
    for x, y in ((42, 84), (158, 84)):
        pygame.draw.circle(canvas, "#FFE36B", (x, y), 11)

# "cracked" is 1 once it lost half of its health
def draw_pea_nut(canvas, cracked=0):
    pygame.draw.rect(canvas, "#D9A45B", (110, 58, 62, 38))
    pygame.draw.rect(canvas, "#9C6A30", (162, 50, 18, 54), border_radius=6)
    pygame.draw.circle(canvas, "#D9A45B", (88, 72), 52)
    pygame.draw.ellipse(canvas, "#D9A45B", (30, 86, 116, 98))
    for x in (56, 88, 120):
        pygame.draw.line(canvas, "#B9823C", (x, 126), (x, 170), 5)
    pygame.draw.line(canvas, "#B9823C", (44, 148), (132, 148), 5)
    if cracked:
        pygame.draw.lines(canvas, "#6B431B", False, [(44, 48), (60, 62), (50, 78), (66, 96)], 7)
        pygame.draw.lines(canvas, "#6B431B", False, [(136, 124), (112, 134), (118, 152), (96, 166)], 7)
    draw_eyes(canvas, (82, 66, 16), (118, 66, 16), look=(1, 0))

MODELS = {
    "squash": draw_squash,
    "jalapeno": draw_jalapeno,
    "hypnoshroom": draw_hypno_shroom,
    "peanut": draw_pea_nut
}
