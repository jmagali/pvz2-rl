"""Shield Zombie: a force field in front of him stops the projectiles in his row and the ones next to it."""
from simulation.pieces import to_ticks

# "gear" is the health of the field
FIELD = 1200
# How long it takes to switch it on for the first time (a guess), and again after it broke, in seconds
FIRST_TIME = 3
AGAIN_TIME = 5
# How far in front of him it is, in cells
AHEAD = 0.35

def spawned(game, zombie):
    zombie.timer = to_ticks(FIRST_TIME)

def act(game, zombie, time):
    if zombie.gear <= 0:
        zombie.timer -= 1
        if zombie.timer <= 0:
            zombie.gear, zombie.timer = FIELD, to_ticks(AGAIN_TIME)
    if zombie.gear > 0:
        game.show("force_field", zombie.x - AHEAD, zombie.row - 1, 0.2, 3, 0.2)
    return False

# Whatever stops him also switches off the field
def held(game, zombie):
    zombie.gear, zombie.timer = 0, to_ticks(AGAIN_TIME)

def covers(game, zombie, projectile, start, end):
    if zombie.gear <= 0 or projectile.speed <= 0 or abs(projectile.row - zombie.row) > 1 or not start <= zombie.x - AHEAD <= end:
        return False
    zombie.gear -= projectile.damage
    return True

RULES = {"spawned": spawned, "act": act, "held": held, "covers": covers}
