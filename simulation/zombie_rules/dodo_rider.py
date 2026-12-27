"""Dodo Rider Zombie: glides over walls and over plants that zombies walk over, and eats the others."""
from simulation.attributes import SPEEDS

# Plants with at least this much health count as a wall. A guess: the wiki only says "certain plants, like Wall-nuts".
WALL = 2000

def act(game, zombie, time):
    plant = game.plant_at(zombie.row, zombie.x)
    # Until its whole body is past the plant
    if plant is None and zombie.flying:
        plant = game.plant_at(zombie.row, zombie.x + 0.5)
    glides = False
    if plant is not None:
        rules = game.plant_types[plant.type]
        glides = not rules["tall"] and (not rules["blocks_zombies"] or plant.max_health >= WALL)
    zombie.flying = "high" if glides else None
    # It is slower in the air
    zombie.pace = SPEEDS["basic"] if glides else None
    return False

# Whatever stops it also brings it down
def held(game, zombie):
    zombie.flying = None

RULES = {"act": act, "held": held}
