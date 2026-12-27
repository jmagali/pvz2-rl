"""Sunday Edition Zombie: he gets very angry once the newspaper is gone."""
from simulation.attributes import SPEEDS

# How much health is left then, and how many times faster he walks and eats
BODY = 490
SPEED, BITE = 4, 5

def act(game, zombie, time):
    if zombie.stage == 0 and zombie.health <= BODY:
        zombie.stage = 1
        zombie.pace = SPEEDS["hungry"] * SPEED
        zombie.bite *= BITE
    return False

RULES = {"act": act, "look": lambda game, zombie: int(zombie.health <= BODY)}
