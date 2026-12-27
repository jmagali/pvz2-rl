"""Rodeo Legend Zombie: a black bull in golden armour with a rider in red. The state says that the rider is gone."""
import pygame
from display.zombie_models.shared import GOLD, Look, TINTS, circle, draw_eyes, dressed, ellipse, line, polygon, rect

SIZE = 1.2

def draw(canvas, look):
    stride = round(18 * look.swing)
    if not look.state:
        rider = pygame.Surface(canvas.get_size(), pygame.SRCALPHA)
        dressed(rider, Look(world=look.world), suit="#C4413A")
        canvas.blit(pygame.transform.smoothscale(rider, (100, 100)), (72, 0))
    skin, body, legs = TINTS[look.tint] if look.tint else ("#8A8F9A", "#34343E", "#24242C")
    for x, move in ((66, stride), (90, -stride), (142, stride), (162, -stride)):
        line(canvas, legs, (x, 140), (x - move, 184), 15)
    ellipse(canvas, body, (48, 76, 136, 82))
    rect(canvas, "#C4413A", (92, 78, 52, 60), 8)
    line(canvas, GOLD, (92, 136), (144, 136), 7)
    line(canvas, body, (180, 100), (194, 142), 7)
    circle(canvas, body, (52, 108), 32)
    ellipse(canvas, skin, (16, 112, 50, 34))
    circle(canvas, GOLD, (22, 136), 8)
    polygon(canvas, GOLD, (32, 84), (72, 84), (52, 66))
    for start, end in (((34, 84), (10, 58)), ((68, 82), (88, 54))):
        line(canvas, GOLD, start, end, 12)
    draw_eyes(canvas, (40, 102, 9), (62, 102, 9), look=(-1, 0))
