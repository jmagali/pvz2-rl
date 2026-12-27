"""Special rules of the plants from Far Future. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# Its timer only runs out when no zombie has bitten it for a while. Then it is whole again.
def infi_nut_act(game, plant):
    plant.health = plant.max_health

def infi_nut_bitten(game, plant, zombie):
    plant.timer = to_ticks(game.plant_types[plant.type]["heal_time"])

def infi_nut_look(game, plant):
    return int(plant.health < plant.max_health)

# These have both feet on something, although plants can't stop them
ON_A_BOARD = ("surfer",)
# "Blover will also cause these zombies to instantly fall to the ground"
PARACHUTES = ("lost_pilot",)

# Blows away all zombies in the air: the ones that fly, and the ones that are thrown, swing or jump
def blover_placed(game, plant, before):
    for zombie in game.zombies:
        if zombie.name in PARACHUTES and zombie.flying:
            zombie.flight, zombie.flying, zombie.timer = None, None, 0
        elif (zombie.flying and zombie.name not in ON_A_BOARD) or (zombie.flight is not None and zombie.flight.height > 0):
            game.show("wind", max(zombie.x - 1, 0), zombie.row, 2, 1)
            zombie.health, zombie.blown_away = 0, True
    game.show("wind", 0, 0, game.cols, game.rows)
    game.lose(plant)

RULES = {
    "blover": {"placed": blover_placed},
    "infinut": {"act": infi_nut_act, "bitten": infi_nut_bitten, "look": infi_nut_look}
}
