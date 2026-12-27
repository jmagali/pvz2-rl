"""Hair Metal Gargantuar: throws an Impunk at half of its health. While metal plays, its guitar hurts the closest plant."""
from simulation.zombie_rules.shared import gargantuar, plant_ahead

# Damage per second
GUITAR = 1000

BASE = gargantuar("impunk")

def act(game, zombie, time):
    BASE["act"](game, zombie, time)
    plant = plant_ahead(game, zombie, game.cols) if game.jam == "metal" and zombie.x < game.cols else None
    if plant is None:
        return False
    game.hurt_plant(plant, GUITAR * time)
    if game.ticks % 3 == 0:
        game.show("guitar", plant.col, zombie.row, max(zombie.x - plant.col, 0.3), 1, 0.3)
    return False

RULES = BASE | {"act": act}
