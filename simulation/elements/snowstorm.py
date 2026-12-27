"""Snowstorm! The same as a sandstorm, but in Frostbite Caves. Slider tiles don't move the zombies in it."""
from simulation.elements.shared import arrive_in_storm, make_ambushes

# The real levels that have them have 1 to 10, and mostly 1 to 4, with 1 to 12 zombies each and mostly 2 to 4
TIMES = 1, 4
SIZES = 2, 4
# How many of each kind come in all the storms of the real levels together
ZOMBIES = {"yeti_imp": 57, "basic": 55, "conehead": 54, "buckethead": 11, "blockhead": 8, "weasel_hoarder": 2, "hunter": 2}

def make(rng, level, rows, cols, zombie_types):
    level["snowstorm"] = make_ambushes(rng, level, "snowstorm", TIMES, SIZES, ZOMBIES, zombie_types)

RULES = {"make": make, "arrive": arrive_in_storm}
