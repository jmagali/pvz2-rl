"""Disco Jetpack Zombie: a dancer from the Disco-tron 3000, in purple."""
from display.zombie_models.shared import circle, dressed, eyes, nothing, polygon, rect

HOVER = 0.22

def hair(canvas, look):
    circle(canvas, "#3B2A3E", (98, 30), 30)
    for x, y in ((68, 42), (128, 42)):
        circle(canvas, "#3B2A3E", (x, y), 17)

def draw(canvas, look):
    for x in (124, 146):
        polygon(canvas, "#6FE3F0", (x, 138), (x + 18, 138), (x + 9, 164 + round(10 * look.swing)))
        rect(canvas, "#D9399F", (x, 86, 18, 54), 8)
    dressed(canvas, look, suit="#8E5AD0", trousers="#5B3A86", dress=nothing, hat=hair, arms="up")
    # The hair must not hide the face
    eyes(canvas)
