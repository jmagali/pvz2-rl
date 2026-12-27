"""Hunter Zombie: throws snowballs. Three of them lock a plant up in ice."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import is_due, plant_ahead

REACH = 4
# How often he throws, in seconds. A guess.
THROW_TIME = 3
# These don't mind the cold either, besides fire plants
COLD_PROOF = ("wintermelon",)

# Always at the closest plant, so a frozen one protects the ones behind it
def act(game, zombie, time):
    if not is_due(zombie):
        return False
    plant = plant_ahead(game, zombie, REACH)
    if plant is None or game.is_frozen(plant):
        return False
    zombie.timer = to_ticks(THROW_TIME)
    game.show("snowball", zombie.x + 0.1, zombie.row + 0.4, plant.col + 0.4 - zombie.x, 0.1, 0.4)
    if game.plant_names[plant.type] not in COLD_PROOF:
        game.add_frost(plant)
    return False

RULES = {"act": act}
