"""Imp Cannon: stands at the right edge and shoots imps over the plants. After a while it explodes into many of them."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import has_arrived, throw_new

# It stands in the last column
STANDS = 8.1
SHOT_TIME = 10
# The column its imps land in is about the middle of the lawn
LANDS = 3.2, 5.2
# After how many shots it explodes, and into how many imps. The wiki only says "eventually" and "a shower", so these are guesses.
SHOTS = 5
SHOWER = 6

def act(game, zombie, time):
    if not has_arrived(zombie, STANDS):
        return False
    zombie.eating = False
    zombie.timer += 1
    if zombie.timer < to_ticks(SHOT_TIME):
        return True
    zombie.timer = 0
    if zombie.stage < SHOTS:
        zombie.stage += 1
        throw_new(game, zombie, "imp_pirate", game.rng.uniform(*LANDS))
        game.show_area("blast", zombie.row, int(STANDS), 0, 0, 0, seconds=0.3)
        return True
    for _ in range(SHOWER):
        row = int(game.rng.integers(game.rows))
        throw_new(game, zombie, "imp_pirate", game.rng.uniform(1.2, 7.8), seconds=1.5, height=2, row=row)
    game.show_area("blast", zombie.row, int(STANDS), 1, 1, 0)
    game.damage(zombie, zombie.health)
    return True

RULES = {"act": act}
