"""Zombie Parrot: a green parrot that carries plants away."""
from display.zombie_models.shared import circle, ellipse, eye, line, polygon

SIZE = 0.8
HOVER = 0.45

def draw(canvas, look):
    wing = round(30 * look.swing)
    polygon(canvas, "#2F8A3A", (120, 90), (92, 100), (150, 60 - wing), (176, 66 - wing))
    polygon(canvas, "#D8362A", (140, 128), (128, 140), (188, 164), (180, 142))
    ellipse(canvas, "#3FAE4B", (62, 78, 94, 68))
    circle(canvas, "#D8362A", (64, 82), 30)
    polygon(canvas, "#F2A53A", (40, 72), (40, 98), (14, 98))
    polygon(canvas, "#56C463", (96, 98), (132, 104), (118, 44 - wing), (90, 40 - wing))
    for x in (90, 112):
        line(canvas, "#F2A53A", (x, 144), (x - 6, 166), 7)
    eye(canvas, 58, 76, 10)
