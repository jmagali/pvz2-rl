"""The zombies may not destroy more than so many plants. Plants that are used up or dug up don't count, which is a guess."""

LIMITS = 5, 6, 10, 10, 5, 1, 2, 2, 2

def make(rng, level, rows, cols, zombie_types):
    level["lose_limit"] = int(rng.choice(LIMITS))

def left(game):
    return game.level["lose_limit"] - game.plants_lost

RULES = {"title": "Keep your plants", "share": 9, "make": make, "lost": lambda game: left(game) < 0, "numbers": lambda game: ((left(game) + 1) / (max(LIMITS) + 1),)}
