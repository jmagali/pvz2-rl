"""Barrel Roller Zombie: a pirate with a thick jumper, who leans on his barrel."""
from display.zombie_models.shared import dressed, rect

def draw(canvas, look):
    dressed(canvas, look, on_head=lambda canvas, look: rect(canvas, "#3E5C86", (66, 22, 64, 20), 8))
