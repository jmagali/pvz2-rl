"""Cart-Head Zombie: an upside-down mine cart on his head."""
from display.zombie_models.shared import METAL, METAL_DARK, circle, dressed, eyes, polygon, rect

def cart(canvas, look):
    polygon(canvas, METAL_DARK, (56, 14), (140, 14), (154, 84), (42, 84))
    rect(canvas, METAL, (38, 76, 120, 12), 4)
    for x in (72, 124):
        circle(canvas, "#4A525A", (x, 10), 10)
    eyes(canvas, 54)

def draw(canvas, look):
    dressed(canvas, look, on_head=cart)
