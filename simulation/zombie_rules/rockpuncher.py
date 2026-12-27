"""Jurassic Rockpuncher: smashes plants and burns the ground, so that nothing can be planted there for a while."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import is_due

SCORCHED_TIME = 25
# Between two punches, in seconds. A guess. The first one comes as soon as he touches a plant.
PUNCH_TIME = 1.5

def act(game, zombie, time):
    is_due(zombie)
    return False

def meets(game, zombie, plant, time):
    zombie.eating = True
    if zombie.timer == 0:
        zombie.timer = to_ticks(PUNCH_TIME)
        game.show("shockwave", plant.col, plant.row, 1, 1, 0.3)
        # A sturdy plant also protects the ground
        if game.pound(plant, game.zombie_types[zombie.name]["smash"]) and not game.plant_types[plant.type]["sturdy"]:
            game.cover("scorched", plant.row, plant.col, plant.type, SCORCHED_TIME, blocks=True)
    return True

RULES = {"act": act, "meets": meets}
