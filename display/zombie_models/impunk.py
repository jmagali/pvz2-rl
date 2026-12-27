"""Impunk: a small punk with a pink mohawk."""
from display.zombie_models.shared import imp, polygon

def mohawk(canvas, look):
    for x, tip in ((76, 64), (92, 90), (110, 118)):
        polygon(canvas, "#FF6FC4", (x - 11, 34), (x + 13, 30), (tip, 0))

def vest(canvas, look):
    polygon(canvas, "#2B2B33", (72, 84), (90, 84), (92, 148), (72, 148))
    polygon(canvas, "#2B2B33", (128, 84), (108, 84), (106, 148), (128, 148))

def draw(canvas, look):
    imp(canvas, look, suit="#F5E663", trousers="#33384A", dress=vest, hat=mohawk)
