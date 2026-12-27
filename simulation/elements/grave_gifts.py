"""Gifts in graves. In Dark Ages, some graves have a sun or plant food on them, which they leave when they are destroyed."""
from simulation.elements.shared import pick

# How common each kind of grave is in all the real levels of Dark Ages together, where None is an ordinary one
GIFTS = {None: 199, "sun": 109, "food": 26}

def make(rng, level, rows, cols, zombie_types):
    level["grave_gifts"] = GIFTS

# A new grave comes up
def grave(game, grave):
    grave.gift = pick(game.rng, game.level["grave_gifts"])

RULES = {"make": make, "grave": grave}
