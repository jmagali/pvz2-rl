"""Ra Zombie: pulls in sun with his staff, and drops it when he dies."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import is_due, steal_sun

# He stops once he has this much
MOST_SUN = 250
# How long he stands still for each sun, and how long it takes until he can pull in the next one, in seconds. Guesses.
PULL_TIME = 1
REST_TIME = 5

def act(game, zombie, time):
    if is_due(zombie) and zombie.gear < MOST_SUN:
        amount = steal_sun(game, zombie)
        if amount:
            zombie.gear += amount
            zombie.timer = to_ticks(REST_TIME)
    if zombie.timer > to_ticks(REST_TIME - PULL_TIME):
        zombie.eating = False
        return True
    return False

def died(game, zombie):
    if zombie.gear:
        game.make_sun(int(zombie.gear), zombie.x + 0.3, zombie.row + 0.4)

RULES = {"act": act, "died": died, "look": lambda game, zombie: int(zombie.timer > to_ticks(REST_TIME - PULL_TIME))}
