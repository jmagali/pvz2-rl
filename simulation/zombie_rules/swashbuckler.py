"""Swashbuckler Zombie: swings on a rope over the first half of the lawn, and lands in the fourth column."""
LANDS = 3.2
SWING_TIME = 2

def spawned(game, zombie):
    game.throw(zombie, zombie.row, LANDS, SWING_TIME, height=1.4)

RULES = {"spawned": spawned}
