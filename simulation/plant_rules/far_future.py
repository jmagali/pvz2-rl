"""Special rules of the plants from Far Future. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# Its timer only runs out when no zombie has bitten it for a while. Then it is whole again.
def infi_nut_act(game, plant):
    plant.health = plant.max_health

def infi_nut_bitten(game, plant, zombie):
    plant.timer = to_ticks(game.plant_types[plant.type]["heal_time"])

def infi_nut_look(game, plant):
    return int(plant.health < plant.max_health)

RULES = {
    "infinut": {"act": infi_nut_act, "bitten": infi_nut_bitten, "look": infi_nut_look}
}
