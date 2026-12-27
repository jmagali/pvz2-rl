"""Imp Porter: a small zombie under a huge backpack. The state says that it is gone."""
from display.zombie_models.shared import METAL, circle, clothes_of, imp, rect

def draw(canvas, look):
    clothes = clothes_of(look.world)
    if not look.state:
        rect(canvas, "#8A5230", (76, 14, 92, 128), 18)
        rect(canvas, "#C4413A", (70, 4, 100, 24), 12)
        rect(canvas, "#6B3A1E", (100, 58, 48, 38), 7)
        circle(canvas, METAL, (154, 118), 13)
    imp(canvas, look, dress=getattr(clothes, "dress", None), hat=getattr(clothes, "hat", None))
