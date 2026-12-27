"""Parachute Rain! In Lost City, Lost Pilots come down in the middle of the lawn, sometimes with Relic Hunters on their ropes."""
from simulation.elements.shared import make_ambushes

# The real levels that have them have 1 to 5, and mostly 1 to 3, with 1 to 7 zombies each and mostly 2 to 6
TIMES = 1, 3
SIZES = 2, 6
ZOMBIES = {"lost_pilot": 123, "relic_hunter": 19}

def make(rng, level, rows, cols, zombie_types):
    level["parachute_rain"] = make_ambushes(rng, level, "parachute_rain", TIMES, SIZES, ZOMBIES, zombie_types)

# How they land is in their own files
RULES = {"make": make}
