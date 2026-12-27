"""Zombie Bull Rider: a small cowboy with a big hat."""
from display.zombie_models.shared import clothes_of, imp

def draw(canvas, look):
    clothes = clothes_of(look.world)
    imp(canvas, look, dress=getattr(clothes, "dress", None), hat=getattr(clothes, "hat", None))
