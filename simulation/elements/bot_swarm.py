"""Bot Swarm! In Far Future, many Bug Bot Imps fall from the sky, and need a second to start."""
from simulation.elements.shared import make_ambushes
from simulation.pieces import to_ticks

# The real levels that have them have 1 to 8, and mostly 2 to 4, with 2 to 24 imps each and mostly 4 to 10
TIMES = 2, 4
SIZES = 4, 10
# Where they land. The wiki only says "past your defenses", so this is a guess.
COLUMNS = 3, 7
FALL_TIME = 1
CHARGE_TIME = 1

def make(rng, level, rows, cols, zombie_types):
    level["bot_swarm"] = make_ambushes(rng, level, "bot_swarm", TIMES, SIZES, {"bug_bot_imp": 1}, zombie_types)

def arrive(game, zombie, spawn):
    x = int(game.rng.integers(COLUMNS[0], COLUMNS[1] + 1)) + 0.2
    game.throw(zombie, zombie.row, x, FALL_TIME, height=0, over_tall=True)
    # Straight down from above the lawn
    zombie.flight.start = x, -1.0
    zombie.stunned = to_ticks(CHARGE_TIME)

RULES = {"make": make, "arrive": arrive}
