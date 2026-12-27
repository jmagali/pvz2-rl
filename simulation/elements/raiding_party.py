"""Raiding Party! In Pirate Seas, many Swashbucklers swing in at the same time."""
from simulation.elements.shared import make_ambushes

# The real levels that have them have 1 to 7, and mostly 1 to 3, with 2 to 16 Swashbucklers each and mostly 3 to 8
TIMES = 1, 3
SIZES = 3, 8

def make(rng, level, rows, cols, zombie_types):
    level["raiding_party"] = make_ambushes(rng, level, "raiding_party", TIMES, SIZES, {"swashbuckler": 1}, zombie_types)

# They swing by themselves
RULES = {"make": make}
