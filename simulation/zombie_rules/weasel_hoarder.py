"""Weasel Hoarder: lets 7 ice weasels loose when the log on her head breaks."""
from simulation.zombie_rules.shared import release_animals

# How much damage the log takes
LOG = 65
WEASELS = 7

def act(game, zombie, time):
    if zombie.stage == 0 and game.zombie_types[zombie.name]["max_health"] - zombie.health >= LOG:
        zombie.stage = 1
        release_animals(game, zombie, "ice_weasel", WEASELS)
    return False

RULES = {"act": act, "look": lambda game, zombie: zombie.stage}
