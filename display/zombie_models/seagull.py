"""Seagull Zombie: hangs from a white seagull."""
from display.zombie_models.shared import circle, dressed, ellipse, eye, polygon

HOVER = 0.18

def draw(canvas, look):
    dressed(canvas, look, arms="up")
    wing = round(16 * look.swing)
    for tip, root in ((8, 84), (192, 116)):
        polygon(canvas, "#F6F8FA", (root, 14), (root, 34), (tip, 26 - wing))
        polygon(canvas, "#6C767E", ((tip * 2 + root) / 3, 25 - wing * 0.67), ((tip * 2 + root) / 3, 21 - wing * 0.67), (tip, 26 - wing))
    ellipse(canvas, "#F6F8FA", (70, 6, 62, 34))
    circle(canvas, "#F6F8FA", (66, 18), 15)
    polygon(canvas, "#F2A53A", (54, 14), (54, 24), (34, 22))
    eye(canvas, 64, 16, 6)
