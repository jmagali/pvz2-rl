"""Lost City Imp Zombie: a small zombie with the headdress of the jungle temple."""
from display.zombie_models.shared import GOLD, circle, imp, polygon, rect

def feathers(canvas, look):
    for x, tip, colour in ((76, 58, "#3FAE4B"), (98, 98, "#C4413A"), (120, 138, "#3FAE4B")):
        polygon(canvas, colour, (x - 11, 36), (x + 11, 36), (tip, 0))
    rect(canvas, GOLD, (64, 32, 68, 11), 4)

def cloth(canvas, look):
    rect(canvas, "#C4413A", (72, 128, 56, 20), 4)
    circle(canvas, GOLD, (98, 100), 9)

def draw(canvas, look):
    imp(canvas, look, suit="#A08A5A", dress=cloth, hat=feathers)
