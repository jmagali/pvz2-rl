"""Pirate Captain Zombie: sends out his parrot to steal plants. "gear" is the health of the parrot on his shoulder."""
from simulation.pieces import to_ticks

RELEASE_TIME = 2.5

def spawned(game, zombie):
    zombie.gear = game.zombie_types["parrot"]["max_health"] if "parrot" in game.zombie_types else 0
    zombie.timer = to_ticks(RELEASE_TIME)

def act(game, zombie, time):
    zombie.load = [parrot for parrot in zombie.load if parrot.health > 0]
    if zombie.gear <= 0 or zombie.load or not game.plants:
        return False
    zombie.timer = max(zombie.timer - 1, 0)
    if zombie.timer == 0:
        parrot = game.add_zombie("parrot", zombie.row, zombie.x, owner=zombie)
        parrot.health, zombie.gear = zombie.gear, 0
        zombie.load, zombie.timer = [parrot], to_ticks(RELEASE_TIME)
    return False

# Whether the parrot is on his shoulder
RULES = {"spawned": spawned, "act": act, "look": lambda game, zombie: int(zombie.gear <= 0)}
