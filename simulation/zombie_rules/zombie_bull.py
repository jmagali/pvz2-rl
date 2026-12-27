"""Zombie Bull: charges at the first plant and throws his rider over it. After that he is slow."""
from simulation.attributes import SPEEDS
from simulation.zombie_rules.shared import throw_new

# How far the rider flies. A guess: the wiki only says that he gets past the plants.
THROW = 4

def spawned(game, zombie):
    zombie.pace = SPEEDS["speedy"]

def meets(game, zombie, plant, time):
    if zombie.stage == 0 and game.is_in_the_way(zombie, plant):
        zombie.stage, zombie.pace = 1, None
        throw_new(game, zombie, "bull_rider", max(zombie.x - THROW, 0.5), height=1.6)
    return False

RULES = {"spawned": spawned, "meets": meets, "look": lambda game, zombie: zombie.stage}
