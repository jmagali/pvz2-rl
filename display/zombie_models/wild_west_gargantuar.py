"""Wild West Gargantuar: a cowboy who hits with a branding iron."""
from display.zombie_models.shared import METAL_DARK, circle, ellipse, gargantuar, imp, pole, polygon, rect

SIZE = 1.45

def vest(canvas, look):
    polygon(canvas, "#7A4A28", (48, 66), (84, 60), (88, 150), (54, 150))
    polygon(canvas, "#7A4A28", (156, 66), (116, 60), (114, 150), (150, 150))

def hat(canvas, look):
    ellipse(canvas, "#5B3626", (46, 24, 80, 16))
    rect(canvas, "#5B3626", (66, 6, 42, 26), 10)

def iron(canvas, lifted):
    pole(canvas, lifted, METAL_DARK, 12, lambda canvas, end: circle(canvas, "#F2671F", end, 19))

def draw(canvas, look):
    gargantuar(canvas, look, dress=vest, hat=hat, weapon=iron, back=imp)
