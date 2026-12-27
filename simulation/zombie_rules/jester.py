"""Jester Zombie: spins, and sends the projectiles that hit him back to the plants."""
from simulation.attributes import SPEEDS
from simulation.pieces import to_ticks

# How long he goes on spinning after a projectile, in seconds. A guess.
SPIN_TIME = 1

def struck(game, zombie, projectile):
    # Not while something holds him, and not from behind
    if zombie.frozen or zombie.stunned or projectile.speed <= 0:
        return False
    game.reflect(projectile)
    zombie.timer = to_ticks(SPIN_TIME)
    return True

def act(game, zombie, time):
    zombie.timer = max(zombie.timer - 1, 0)
    zombie.pace = SPEEDS["speedy"] if zombie.timer else None
    zombie.immune = ("bean",) if zombie.timer else ()
    return False

RULES = {"struck": struck, "act": act, "look": lambda game, zombie: int(zombie.timer > 0)}
