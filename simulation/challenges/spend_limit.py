"""No more than so much sun for the whole level. The real level is lost by spending more. Ours doesn't let anyone do that."""

# Without the 500 of Wild West - Day 11, which is a very small level
LIMITS = 1800, 3000, 1500, 2250, 3500, 2000, 2000, 1750

def make(rng, level, rows, cols, zombie_types):
    level["spend_limit"] = int(rng.choice(LIMITS))

def left(game):
    return game.level["spend_limit"] - game.sun_spent

RULES = {
    "title": "Spend little sun", "share": 9, "excludes": ("conveyor", "last_stand", "produce_sun"), "make": make,
    "ready": lambda game, plant_type: game.plant_types[plant_type]["sun_cost"] <= left(game),
    "numbers": lambda game: (left(game) / max(LIMITS),)
}
