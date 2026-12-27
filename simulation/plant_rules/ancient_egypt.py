"""Special rules of the plants from Ancient Egypt. See plant_rules/__init__.py."""
from simulation.pieces import ZOMBIE_WIDTH, to_ticks

# How long Bonk Choy's fist stays stretched out after a punch, in seconds. Only changes how it looks.
PUNCH_SECONDS = 0.2

# Hits the closest zombie that is on its own tile or the ones right in front of and behind it
def bonk_choy_act(game, plant):
    stats = game.plant_types[plant.type]
    middle = plant.col + 0.5
    near = game.zombies_between(plant.row, plant.col - 1, plant.col + 2)
    if near:
        target = min(near, key=lambda zombie: abs(zombie.x + ZOMBIE_WIDTH / 2 - middle))
        game.damage(target, stats["damage"])
        plant.side = 1 if target.x + ZOMBIE_WIDTH / 2 >= middle else -1
        plant.timer = to_ticks(stats["attack_interval"])

def bonk_choy_look(game, plant):
    interval = game.plant_types[plant.type]["attack_interval"]
    return plant.side if plant.timer > to_ticks(interval - PUNCH_SECONDS) else 0

# It is used up by the first zombie that steps on it
def iceberg_lettuce_stepped_on(game, plant, zombie):
    game.freeze(zombie, game.plant_types[plant.type]["freeze_time"])
    game.lose(plant)
    return True

RULES = {
    "bonkchoy": {"act": bonk_choy_act, "look": bonk_choy_look},
    "iceberglettuce": {"stepped_on": iceberg_lettuce_stepped_on}
}
