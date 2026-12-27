"""Mecha-Football Zombie: a robot in football gear that pushes with its shoulders."""
from display.zombie_models.shared import METAL, METAL_DARK, TINTS, circle, draw_eyes, line, rect

SIZE = 1.25

def draw(canvas, look):
    stride = 6 if look.eating else round(14 * look.swing)
    lean = -10 if look.eating else 0
    for x, move in ((80, stride), (126, -stride)):
        line(canvas, METAL_DARK, (x, 138), (x - move, 178), 22)
        rect(canvas, "#4A525A", (x - move - 22, 174, 42, 13), 5)
    rect(canvas, "#3E7FC4", (46 + lean, 74, 112, 76), 22)
    rect(canvas, "#F4F7FA", (90 + lean, 98, 24, 32), 3)
    for x in (52, 150):
        circle(canvas, METAL, (x + lean, 86), 26)
    line(canvas, METAL, (44 + lean, 100), (18 + lean, 108), 20)
    circle(canvas, "#C4413A", (92 + lean, 44), 36)
    rect(canvas, TINTS[look.tint][0] if look.tint else "#A9C0C4", (58 + lean, 36, 56, 30), 10)
    draw_eyes(canvas, (72 + lean, 50, 9), (96 + lean, 50, 9), look=(-1, 0))
    for y in (64, 74):
        line(canvas, "#F4F7FA", (52 + lean, y), (88 + lean, y), 5)
