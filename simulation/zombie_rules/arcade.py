"""Arcade Zombie: crushes plants with the arcade machine he pushes."""
from simulation.zombie_rules.shared import give_load, push

CRUSH = 4000

RULES = {
    "spawned": lambda game, zombie: give_load(game, zombie, "arcade_machine"),
    "act": lambda game, zombie, time: push(game, zombie, time, CRUSH)
}
