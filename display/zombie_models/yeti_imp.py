"""Yeti Imp: small, blue and covered in white fur."""
from display.zombie_models.shared import imp, polygon

def fur(canvas, look):
    for x in range(70, 130, 14):
        polygon(canvas, "#F4FAFF", (x, 142), (x + 15, 142), (x + 7, 164))

def hood(canvas, look):
    polygon(canvas, "#F4FAFF", (60, 76), (60, 34), (74, 26), (84, 12), (98, 20), (112, 10), (122, 26), (136, 34), (138, 78), (126, 74), (124, 42), (74, 42), (72, 74))

def draw(canvas, look):
    imp(canvas, look, suit="#F4FAFF", trousers="#D3E8F7", skin="#9CC4E0", dress=fur, hat=hood)
