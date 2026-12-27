"""No more than so many plants on the lawn at the same time. The real level is lost with one more. Ours doesn't let anyone plant it."""

LIMITS = 14, 16, 18, 15, 16, 16, 15, 15, 15, 15, 15

def make(rng, level, rows, cols, zombie_types):
    level["max_plants"] = int(rng.choice(LIMITS))

def left(game):
    return game.level["max_plants"] - len(game.plants) - len(game.lily_pads)

RULES = {
    "title": "Few plants", "share": 11, "excludes": ("conveyor",), "make": make, "ready": lambda game, plant_type: left(game) > 0,
    "numbers": lambda game: (left(game) / max(LIMITS),)
}
