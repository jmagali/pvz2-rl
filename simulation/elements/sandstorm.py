"""Sandstorm! In Ancient Egypt, a storm carries some zombies of a wave past the first plants. They can be hurt on the way."""
from simulation.elements.shared import arrive_in_storm, make_ambushes

# The real levels that have them have 1 to 7, and mostly 1 to 4, with 1 to 15 zombies each and mostly 3 to 6
TIMES = 1, 4
SIZES = 3, 6
# How many of each kind come in all the storms of the real levels together
ZOMBIES = {"basic": 202, "conehead": 33, "explorer": 29, "buckethead": 19, "ra": 13, "tomb_raiser": 9, "pharaoh": 2}

def make(rng, level, rows, cols, zombie_types):
    level["sandstorm"] = make_ambushes(rng, level, "sandstorm", TIMES, SIZES, ZOMBIES, zombie_types)

RULES = {"make": make, "arrive": arrive_in_storm}
