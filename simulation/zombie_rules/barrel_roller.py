"""Barrel Roller Zombie: crushes plants with the barrel he pushes, until it breaks."""
from simulation.zombie_rules.shared import give_load, push

# Damage per second to the plants under the barrel
CRUSH = 4000

RULES = {
    "spawned": lambda game, zombie: give_load(game, zombie, "barrel"),
    "act": lambda game, zombie, time: push(game, zombie, time, CRUSH)
}
