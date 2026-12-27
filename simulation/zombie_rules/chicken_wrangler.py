"""Chicken Wrangler Zombie: lets 13 chickens loose when his wire breaks, or when he gets to a plant."""
from simulation.zombie_rules.shared import release_animals

# How much damage the wire takes
WIRE = 80
CHICKENS = 13

def release(game, zombie):
    if zombie.stage == 0:
        zombie.stage = 1
        release_animals(game, zombie, "chicken", CHICKENS)

def act(game, zombie, time):
    if game.zombie_types[zombie.name]["max_health"] - zombie.health >= WIRE:
        release(game, zombie)
    return False

def meets(game, zombie, plant, time):
    if game.is_in_the_way(zombie, plant):
        release(game, zombie)
    return False

RULES = {"act": act, "meets": meets, "look": lambda game, zombie: zombie.stage}
