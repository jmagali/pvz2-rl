"""Peasants: rough tunics with a rope and a hood."""
from display.zombie_models.shared import GOLD, line, polygon, rect

SUIT, TROUSERS = "#7D6A45", "#5A4B3A"
FLAG = "#5B3A86"

def dress(canvas, look):
    polygon(canvas, "#7D6A45", (72, 130), (128, 130), (134, 158), (66, 158))
    line(canvas, "#D7C08A", (74, 130), (124, 130), 6)
    rect(canvas, "#97814F", (104, 98, 18, 18), 3)

def hat(canvas, look):
    polygon(canvas, "#8C4B3C", (64, 46), (72, 24), (100, 18), (128, 28), (134, 48), (126, 40), (72, 38))
    polygon(canvas, "#8C4B3C", (120, 24), (156, 36), (130, 46))

def cone(canvas):
    polygon(canvas, "#F07A1A", (66, 38), (130, 38), (98, 9))

# A crown
def flag(canvas, x, y):
    polygon(canvas, GOLD, (x - 15, y + 11), (x - 17, y - 10), (x - 7, y), (x, y - 14), (x + 7, y), (x + 17, y - 10), (x + 15, y + 11))
