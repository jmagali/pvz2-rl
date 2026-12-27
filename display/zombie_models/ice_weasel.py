"""Ice Weasel: small, white and fast."""
from display.zombie_models.shared import BLACK, circle, ellipse, eye, line

SIZE = 0.55

def draw(canvas, look):
    step = round(18 * look.swing)
    for x, move in ((70, step), (88, -step), (134, step), (150, -step)):
        line(canvas, "#D3E8F7", (x, 148), (x - move, 180), 11)
    line(canvas, "#F4FAFF", (158, 124), (190, 86), 17)
    ellipse(canvas, "#F4FAFF", (42, 104, 132, 52))
    circle(canvas, "#F4FAFF", (48, 104), 31)
    for x in (34, 68):
        circle(canvas, "#A9D8F2", (x, 78), 10)
    circle(canvas, BLACK, (18, 112), 7)
    eye(canvas, 44, 98, 11)
