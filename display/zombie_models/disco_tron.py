"""Disco-tron 3000: a robot with speakers and a disco ball. It lights up while it dances."""
from display.zombie_models.shared import METAL, circle, draw_eyes, line, rect

SIZE = 1.2

def draw(canvas, look):
    dance = round(12 * look.swing) if look.state else 0
    stride = 0 if look.state else round(12 * look.swing)
    for x, move in ((78, stride), (124, -stride)):
        line(canvas, "#5B3A86", (x + dance, 140), (x - move, 178), 19)
        rect(canvas, "#3B2A5E", (x - move - 20, 174, 38, 13), 5)
    rect(canvas, "#8E5AD0", (42 + dance, 66, 116, 84), 16)
    for x in (70, 130):
        circle(canvas, "#3B2A5E", (x + dance, 114), 23)
        circle(canvas, "#6FE3F0" if look.state else METAL, (x + dance, 114), 11)
    circle(canvas, "#D6DEE8", (100 + dance, 38), 34)
    for i in range(8):
        colour = ("#FF6FC4", "#FFE04A", "#6FE3F0")[(i + look.pose // 3) % 3] if look.state else "#AEB9C6"
        rect(canvas, colour, (76 + dance + i % 4 * 13, 16 + i // 4 * 38, 9, 9), 2)
    draw_eyes(canvas, (88 + dance, 40, 10), (112 + dance, 40, 10), look=(-1, 0))
