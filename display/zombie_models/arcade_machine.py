"""The machine of an Arcade Zombie. Its screen flickers while 8-bit music plays."""
from display.zombie_models.shared import BLACK, circle, line, rect

def draw(canvas, look):
    rect(canvas, "#5B3A86", (42, 8, 118, 176), 10)
    rect(canvas, "#D9399F", (42, 8, 118, 26), 8)
    rect(canvas, "#0E1420", (56, 44, 90, 64), 6)
    colour = ("#7BE04A", "#6FE3F0")[look.pose // 4 % 2] if look.state else "#4A6A52"
    for x, y, width in ((84, 54, 34), (76, 66, 50), (76, 78, 14), (112, 78, 14), (84, 90, 34)):
        rect(canvas, colour, (x, y, width, 12))
    rect(canvas, "#7A4FB0", (30, 116, 134, 22), 6)
    line(canvas, BLACK, (62, 124), (58, 106), 5)
    circle(canvas, "#D8362A", (58, 104), 8)
    for x in (100, 120, 140):
        circle(canvas, "#F5E663", (x, 126), 6)
    rect(canvas, "#0E1420", (82, 152, 38, 18), 4)
