"""The tent of an Imp Porter: every 10 seconds, an ordinary zombie comes out of it."""
from simulation.pieces import to_ticks

EVERY = 10
# What comes out, and how often
ZOMBIES, CHANCES = ("basic", "conehead", "buckethead"), (0.6, 0.3, 0.1)

def act(game, zombie, time):
    zombie.timer += 1
    if zombie.timer >= to_ticks(EVERY):
        zombie.timer = 0
        game.add_zombie(ZOMBIES[int(game.rng.choice(3, p=CHANCES))], zombie.row, zombie.x)
    return True

RULES = {"act": act}
