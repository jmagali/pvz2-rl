"""Pianist Zombie: plays on the piano that he pushes in front of him."""
from display.zombie_models.shared import BLACK, GOLD, METAL_DARK, circle, draw_eyes, ellipse, dressed, music, nothing, polygon, rect, small

def bowler(canvas, look):
    ellipse(canvas, "#3B2A2A", (56, 30, 84, 15))
    ellipse(canvas, "#3B2A2A", (70, 8, 58, 48))
    rect(canvas, "#C4413A", (70, 28, 58, 7))
    draw_eyes(canvas, (80, 58, 13), (108, 58, 13), look=(-1, 0))

def draw(canvas, look):
    small(canvas, lambda whole, look: dressed(whole, look, suit="#A8322D", dress=nothing, hat=bowler), look, 0.86)
    rect(canvas, "#6B3A1E", (4, 62, 84, 118), 6)
    rect(canvas, "#8A5230", (12, 72, 60, 40), 4)
    for i in range(4):
        circle(canvas, GOLD, (22 + 13 * i, 92), 4)
    rect(canvas, "#F6F2E4", (62, 118, 44, 13), 3)
    for x in (72, 82, 92):
        rect(canvas, BLACK, (x, 118, 4, 7))
    for x in (22, 72):
        circle(canvas, METAL_DARK, (x, 180), 9)

EFFECTS = {"music": music}
