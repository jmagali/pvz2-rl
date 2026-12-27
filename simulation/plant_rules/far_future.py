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

# The 5 x 5 tiles around it without the corners, as two areas that overlap
PULSE = ((1, 2, 2), (2, 1, 1))

# Switches off all machines around it. This lasts twice as long for slow ones, and doesn't start again for ones that stand still.
def em_peach_placed(game, plant, before):
    seconds = game.plant_types[plant.type]["off_time"]
    for area in PULSE:
        for zombie in game.zombies_in_area(plant.row, plant.col, *area):
            if game.zombie_types[zombie.name]["machine"] and not zombie.stunned:
                game.stun(zombie, seconds * (2 if zombie.chilled or zombie.slowed else 1))
                game.show("sparks", zombie.x - 0.2, zombie.row, 1, 1, 1)
        game.show_area("pulse", plant.row, plant.col, *area)
    game.lose(plant)

RULES = {
    "empeach": {"placed": em_peach_placed},
    "blover": {"placed": blover_placed},
    "infinut": {"act": infi_nut_act, "bitten": infi_nut_bitten, "look": infi_nut_look}
}
