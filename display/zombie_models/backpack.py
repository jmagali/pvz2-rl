"""The backpack of an Imp Porter, on the ground."""
from display.zombie_models.shared import METAL, circle, rect

def draw(canvas, look):
    rect(canvas, "#8A5230", (46, 70, 108, 114), 20)
    rect(canvas, "#C4413A", (38, 56, 122, 30), 14)
    rect(canvas, "#6B3A1E", (70, 116, 60, 46), 8)
    circle(canvas, METAL, (150, 146), 14)
