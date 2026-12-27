"""Low Tide! In Big Wave Beach the water goes out for one wave, and zombies with seaweed on their heads come out of the wet sand."""
from simulation.elements.shared import make_ambushes
from simulation.pieces import RISE_SECONDS, to_ticks

# The real levels that have them have 1 to 3, with 1 to 16 zombies each and mostly 5 to 10
TIMES = 1, 2
SIZES = 5, 10
# How many of each kind come in all of them in the real levels together. There are two kinds of ordinary zombies in this world.
ZOMBIES = {"imp_mermaid": 157, "basic": 55, "conehead": 42, "buckethead": 30, "octo": 11, "surfer": 8}
# How many columns stay under water
TIDE = 1

def make(rng, level, rows, cols, zombie_types):
    level["low_tide"] = make_ambushes(rng, level, "low_tide", TIMES, SIZES, ZOMBIES, zombie_types)
    for wave in level["low_tide"]:
        level["water"]["tides"][wave] = TIDE

# Anywhere on the sand that the water can reach
def arrive(game, zombie, spawn):
    zombie.x = int(game.rng.integers(game.cols - game.tide_line, game.cols - game.tide)) + 0.2
    zombie.rising = to_ticks(RISE_SECONDS)

RULES = {"make": make, "arrive": arrive}
