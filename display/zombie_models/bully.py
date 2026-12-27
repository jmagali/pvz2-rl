"""Jurassic Bully: big and strong, with a dinosaur bone on his head."""
from display.zombie_models.shared import TINTS, circle, dressed, ellipse, polygon

SIZE = 1.15

def skull(canvas, look):
    polygon(canvas, "#F4F0E2", (58, 46), (60, 22), (98, 10), (136, 22), (138, 48))
    for x, tip in ((68, 46), (128, 150)):
        polygon(canvas, "#F4F0E2", (x - 11, 26), (x + 11, 26), (tip, 0))

def muscles(canvas, look):
    ellipse(canvas, "#A8BC8C", (56, 80, 88, 48))
    polygon(canvas, "#7A4E26", (64, 122), (136, 122), (140, 154), (118, 146), (100, 160), (82, 146), (62, 154))

def draw(canvas, look):
    dressed(canvas, look, suit="#A8BC8C", dress=muscles, hat=skull)
    for x, y in ((32, 102), (60, 102)):
        circle(canvas, TINTS[look.tint][0] if look.tint else "#A8BC8C", (x, y), 17)
