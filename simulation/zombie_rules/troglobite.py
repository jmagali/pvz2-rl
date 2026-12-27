"""Troglobite: crushes plants with the three blocks of ice he pushes. Each has a Yeti Imp inside."""
from simulation.zombie_rules.shared import give_load, push

BLOCKS = 3
CRUSH = 4000

RULES = {
    "spawned": lambda game, zombie: give_load(game, zombie, "ice_block", BLOCKS),
    "act": lambda game, zombie, time: push(game, zombie, time, CRUSH)
}
