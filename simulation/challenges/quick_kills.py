"""So many zombies have to die within so many seconds, once at any time in the level."""
from simulation.pieces import to_ticks

# As (zombies, seconds)
GOALS = (10, 5), (20, 30), (5, 5), (8, 10), (20, 8)

def make(rng, level, rows, cols, zombie_types):
    # The last wave is the largest, and has to have more than enough of them
    last = sum(spawn["time"] >= level["waves"][-1]["time"] for spawn in level["spawns"])
    fitting = [goal for goal in GOALS if goal[0] <= last * 0.7]
    if not fitting:
        return False
    level["quick_kills"] = list(fitting[int(rng.integers(len(fitting)))])

def start(game):
    game.kill_times, game.most_kills = [], 0

# How many died within the last seconds
def recent(game):
    since = game.ticks - to_ticks(game.level["quick_kills"][1])
    return sum(time > since for time in game.kill_times)

def died(game, zombie):
    if not game.zombie_types[zombie.name]["thing"]:
        game.kill_times.append(game.ticks)
        game.most_kills = max(game.most_kills, recent(game))

def unmet(game):
    return game.most_kills < game.level["quick_kills"][0]

def numbers(game):
    zombies, seconds = game.level["quick_kills"]
    return (zombies - recent(game)) / 20 if unmet(game) else 0, seconds / 30

RULES = {"title": "Quick kills", "share": 5, "make": make, "start": start, "died": died, "unmet": unmet, "numbers": numbers}
