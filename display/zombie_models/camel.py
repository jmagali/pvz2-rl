"""Camel Zombies: each one holds a stone with a part of a camel on it. The state says which part, and 3 is without a stone."""
from display.zombie_models.shared import BLACK, METAL_DARK, TINTS, circle, dressed, ellipse, line, polygon, rect

STONE, CAMEL = "#D9BE86", "#9A6A35"

def draw(canvas, look):
    dressed(canvas, look, arms=None)
    if look.state == 3:
        return
    rect(canvas, STONE, (18, 74, 132, 84), 8)
    if look.state == 0:
        polygon(canvas, CAMEL, (150, 140), (150, 112), (92, 124), (66, 96), (34, 94), (32, 108), (58, 114), (76, 146))
        circle(canvas, BLACK, (52, 101), 4)
    else:
        ellipse(canvas, CAMEL, (44, 88, 78, 52))
        rect(canvas, CAMEL, (18, 114, 132 if look.state == 1 else 100, 28))
        if look.state == 2:
            line(canvas, CAMEL, (116, 118), (134, 146), 8)
    for x in (30, 138):
        circle(canvas, METAL_DARK, (x, 82), 4)
    hands = [(44, 156), (120, 156)]
    for x, y in hands:
        circle(canvas, TINTS[look.tint][0] if look.tint else "#A9B89A", (x, y), 9)
