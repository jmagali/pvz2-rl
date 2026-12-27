"""A Poncho Zombie with a metal grate under his poncho, which shows once the poncho is gone."""
from display.zombie_models.shared import METAL, dressed, polygon, rect

def poncho(canvas, look):
    polygon(canvas, "#C4413A", (80, 82), (118, 82), (150, 146), (50, 146))
    polygon(canvas, "#F2A53A", (69, 104), (129, 104), (136, 116), (63, 116))
    polygon(canvas, "#3F8F7B", (58, 126), (142, 126), (147, 137), (53, 137))

def grate(canvas, look):
    rect(canvas, METAL, (60, 82, 78, 72), 6)
    for x in (74, 90, 106, 122):
        rect(canvas, "#3E464E", (x - 4, 90, 7, 56), 3)

def draw(canvas, look):
    dressed(canvas, look, dress=grate if look.state else poncho)
