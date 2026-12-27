"""Robo-Cone Zombie: a small zombie in a huge robot with a pointed roof."""
from display.zombie_models.shared import METAL, METAL_DARK, TINTS, draw_eyes, line, polygon, rect

SIZE = 1.2

def draw(canvas, look):
    stride = round(12 * look.swing)
    for x, move in ((76, stride), (122, -stride)):
        line(canvas, METAL_DARK, (x, 140), (x - move, 176), 20)
        rect(canvas, "#4A525A", (x - move - 20, 172, 38, 15), 5)
    rect(canvas, "#F07A1A", (44, 78, 110, 70), 18)
    line(canvas, METAL, (56, 104), (18, 124 - round(8 * look.swing) if look.eating else 124), 18)
    polygon(canvas, "#F07A1A", (52, 82), (148, 82), (100, 2))
    polygon(canvas, "#F4F7FA", (70, 54), (130, 54), (122, 40), (78, 40))
    rect(canvas, TINTS[look.tint][0] if look.tint else "#A9C0C4", (64, 76, 70, 44), 16)
    draw_eyes(canvas, (84, 98, 11), (112, 98, 11), look=(-1, 0))
