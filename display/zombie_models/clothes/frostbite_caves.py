"""Cave zombies: furs, wild hair and a bone."""
from display.zombie_models.shared import circle, ellipse, line, polygon

SUIT, TROUSERS = "#A9743F", "#A9B4A0"

def dress(canvas, look):
    # The ragged edge of the fur
    polygon(canvas, "#A9743F", (72, 136), (128, 136), (132, 160), (118, 150), (108, 164), (96, 150), (84, 164), (76, 150), (66, 158))
    for x, y in ((86, 104), (110, 116), (90, 132)):
        ellipse(canvas, "#7A4E26", (x - 7, y - 4, 14, 9))

def hat(canvas, look):
    polygon(canvas, "#5A3A22", (64, 46), (60, 22), (76, 28), (84, 12), (98, 24), (112, 10), (118, 26), (136, 22), (132, 50), (124, 34), (72, 34))
    line(canvas, "#F4F0E2", (112, 16), (136, 6), 7)
    circle(canvas, "#F4F0E2", (137, 3), 5)

# A carved bone and stone instead of a cone and a bucket would hide that they are as strong as those in other worlds
def cone(canvas):
    polygon(canvas, "#F07A1A", (66, 38), (130, 38), (98, 9))
    polygon(canvas, "#F4FAFF", (80, 24), (116, 24), (98, 9))

def bucket(canvas):
    polygon(canvas, "#87919A", (64, 42), (132, 42), (122, 8), (74, 8))
    polygon(canvas, "#F4FAFF", (72, 14), (124, 14), (122, 6), (74, 6))

# The hand on the wall of a cave
def flag(canvas, x, y):
    ellipse(canvas, "#F4E3C0", (x - 9, y - 2, 18, 17))
    for dx, dy in ((-13, -3), (-7, -14), (0, -17), (7, -14)):
        line(canvas, "#F4E3C0", (x, y + 4), (x + dx, y + dy), 5)
