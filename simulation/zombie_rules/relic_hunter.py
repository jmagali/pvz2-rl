"""Relic Hunter Zombie: swings in on a rope, and lands somewhere from the fourth to the sixth column."""
COLUMNS = 3, 5
SWING_TIME = 2

def spawned(game, zombie):
    game.throw(zombie, zombie.row, int(game.rng.integers(COLUMNS[0], COLUMNS[1] + 1)) + 0.2, SWING_TIME, height=1.4)

RULES = {"spawned": spawned}
