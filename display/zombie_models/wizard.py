"""Wizard Zombie: with a pointed hat, and a wand that turns plants into sheep."""
from display.zombie_models.shared import GOLD, WOOD, circle, draw_eyes, dressed, ellipse, line, polygon, thrown

def hat(canvas, look):
    polygon(canvas, "#4A3FA8", (58, 42), (138, 42), (116, 14), (140, 0), (92, 6))
    ellipse(canvas, "#4A3FA8", (46, 32, 104, 17))
    circle(canvas, GOLD, (98, 26), 6)
    polygon(canvas, "#E8E2D0", (76, 78), (120, 78), (100, 134))

def robe(canvas, look):
    polygon(canvas, "#4A3FA8", (74, 84), (126, 84), (140, 172), (60, 172))
    for x, y in ((80, 150), (120, 140), (112, 162)):
        circle(canvas, GOLD, (x, y), 5)

def draw(canvas, look):
    dressed(canvas, look, dress=robe, hat=hat)
    line(canvas, WOOD, (32, 112), (22, 58), 7)
    circle(canvas, "#FF8BE0", (21, 54), 11)

# What a plant looks like under his spell
def sheep(canvas):
    for x in (74, 98, 122, 140):
        line(canvas, "#4A4A4A", (x, 150), (x, 178), 9)
    for x, y, radius in ((72, 122, 27), (100, 108, 31), (130, 118, 29), (102, 136, 31), (136, 138, 20)):
        circle(canvas, "#FBFBF7", (x, y), radius)
    ellipse(canvas, "#4A4A4A", (34, 92, 44, 52))
    line(canvas, "#4A4A4A", (72, 98), (88, 104), 11)
    circle(canvas, "#FBFBF7", (60, 90), 15)
    draw_eyes(canvas, (46, 114, 8), (64, 114, 8), look=(-1, 0))

def spark(canvas):
    for x, y, radius in ((100, 100, 46), (48, 60, 18), (156, 72, 22), (128, 156, 18), (54, 146, 14)):
        circle(canvas, "#FF8BE0", (x, y), radius)

SPELLS = {"enchanted": sheep}
EFFECTS = {"magic": thrown(spark, 0.4, 0.5)}
