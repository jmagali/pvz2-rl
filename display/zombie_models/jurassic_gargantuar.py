"""Jurassic Gargantuar: the strongest one, who hits with the bone of a dinosaur."""
from display.zombie_models.shared import circle, gargantuar, imp, line, pole, polygon

SIZE = 1.55

def leaves(canvas, look):
    for x in range(48, 146, 20):
        polygon(canvas, "#4B7A2E", (x, 134), (x + 24, 134), (x + 11, 170))
    line(canvas, "#7A4E26", (58, 66), (102, 92), 6)
    line(canvas, "#7A4E26", (148, 66), (102, 92), 6)
    polygon(canvas, "#F4F0E2", (92, 90), (112, 90), (102, 118))

def skull(canvas, look):
    polygon(canvas, "#F4F0E2", (56, 42), (58, 18), (86, 6), (114, 18), (116, 42), (86, 32))
    for x, tip in ((62, 42), (110, 130)):
        polygon(canvas, "#F4F0E2", (x - 8, 22), (x + 8, 22), (tip, 2))

def bone(canvas, lifted):
    def end(canvas, place):
        for dx, dy in ((-9, -9), (9, 9)):
            circle(canvas, "#F4F0E2", (place[0] + dx + 4, place[1] + dy - 2), 14)
    pole(canvas, lifted, "#F4F0E2", 17, end)

def draw(canvas, look):
    gargantuar(canvas, look, suit="#A8BC8C", trousers="#8CA073", dress=leaves, hat=skull, weapon=bone, back=imp)
