"""No lawn mowers: the first zombie that gets into the house loses the level."""

def make(rng, level, rows, cols, zombie_types):
    level["no_mowers"] = True

def start(game):
    game.mowers = [None] * game.rows

RULES = {"title": "No lawn mowers", "share": 10, "make": make, "start": start}
