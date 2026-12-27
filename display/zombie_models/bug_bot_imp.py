"""Bug Bot Imp: a small zombie in a robot that looks like a beetle."""
from display.zombie_models.shared import METAL_DARK, TINTS, circle, draw_eyes, ellipse, inner, line

SIZE = 0.8

def draw(canvas, look):
    step = round(10 * look.swing)
    for i, x in enumerate((62, 98, 134)):
        line(canvas, METAL_DARK, (x, 140), (x - 12 + (step if i % 2 else -step), 182), 9)
    ellipse(canvas, "#3FAE4B", (40, 72, 128, 88))
    inner(canvas, (108, 76), (118, 156))
    circle(canvas, "#A9C0C4" if not look.tint else TINTS[look.tint][0], (66, 100), 34)
    for x in (52, 84):
        line(canvas, METAL_DARK, (x, 72), (x - 10, 44), 5)
        circle(canvas, "#56E0EE", (x - 10, 42), 7)
    draw_eyes(canvas, (52, 100, 11), (78, 100, 11), look=(-1, 0))
