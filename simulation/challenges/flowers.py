"""A line of flowers: the level is lost when a zombie on the ground touches it, even if the lawn mowers are still there."""
from simulation.elements.shared import pick
from simulation.pieces import ZOMBIE_WIDTH

# Left of which column they are, counted from 0, and in how many of the 16 real levels that say so
LINES = {1: 3, 3: 4, 4: 4, 5: 4, 6: 1}

def make(rng, level, rows, cols, zombie_types):
    level["flowers"] = pick(rng, LINES)

# Flying zombies and those in a storm pass over them. One that was thrown behind them only does harm if it comes back.
def lost(game):
    line = game.level["flowers"]
    return any(
        zombie.x <= line <= zombie.x + ZOMBIE_WIDTH / 2 and not zombie.flying and zombie.flight is None and zombie.storm is None
        and zombie.health > 0 and not game.zombie_types[zombie.name]["thing"] for zombie in game.zombies
    )

RULES = {"title": "Flowers", "share": 21, "make": make, "lost": lost, "numbers": lambda game: (game.level["flowers"] / game.cols,)}
