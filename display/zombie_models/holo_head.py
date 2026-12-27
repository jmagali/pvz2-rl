"""Holo Head Zombie: his head is a big glowing hologram."""
from display.zombie_models.shared import dressed, eyes, line, nothing, rect

def hologram(canvas, look):
    rect(canvas, "#4A525A", (74, 80, 50, 12), 4)
    rect(canvas, "#56E0EE", (48, 0, 102, 82), 12)
    rect(canvas, "#A9F4FA", (56, 8, 86, 66), 8)
    for y in (20, 66):
        line(canvas, "#56E0EE", (60, y), (138, y), 3)
    eyes(canvas, 44)

def draw(canvas, look):
    dressed(canvas, look, hat=nothing, on_head=hologram)
