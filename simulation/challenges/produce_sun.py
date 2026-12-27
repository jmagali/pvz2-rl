"""At least so much sun has to be collected before the last zombie is gone. Sun from the sky counts too, which is a guess."""

# Without the 6000 and 7500 of two levels that are longer than ours
GOALS = 2000, 5000, 5000, 2500, 2000, 5000, 3000, 3500, 4000, 2000, 2000, 1750, 1000, 2500

def make(rng, level, rows, cols, zombie_types):
    level["produce_sun"] = int(rng.choice(GOALS))

def missing(game):
    return max(game.level["produce_sun"] - game.sun_made, 0)

RULES = {
    "title": "Collect sun", "share": 16, "excludes": ("conveyor", "last_stand", "spend_limit"), "make": make, "unmet": lambda game: missing(game) > 0,
    "numbers": lambda game: (missing(game) / max(GOALS),)
}
