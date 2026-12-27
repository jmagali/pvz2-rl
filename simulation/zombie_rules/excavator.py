"""Excavator Zombie: his shovel stops straight shots, and throws plants back over his head."""
from simulation.zombie_rules.shared import shove

# How far, in tiles
THROW = 3
# How long he digs for each plant, in seconds. A guess.
DIG_TIME = 1

# "gear" is 1 while he has his shovel. Nothing can damage it, but it is made of metal.
def spawned(game, zombie):
    zombie.gear = 1

def unmetal(game, zombie):
    zombie.gear = 0

def struck(game, zombie, projectile):
    return zombie.gear > 0 and projectile.speed > 0 and not game.plant_types[projectile.type]["lobbed"]

# Plants land three tiles behind him. If they can't stay there, they go to the next free tile, or off the lawn.
def meets(game, zombie, plant, time):
    if not zombie.gear or not game.is_in_the_way(zombie, plant):
        return False
    zombie.eating = True
    zombie.swing += time
    if zombie.swing < DIG_TIME - 0.01:
        return True
    zombie.swing = 0
    last = game.cols - 1
    if game.grid[plant.row][plant.col] is not plant:
        game.crush(plant)
        return True
    cols = range(min(plant.col + THROW, last), game.cols) if plant.col < last else ()
    col = next((col for col in cols if game.is_free(plant.row, col) and game.can_stand(plant.row, col, plant.type)), None)
    shove(game, plant, col)
    return True

RULES = {"spawned": spawned, "unmetal": unmetal, "struck": struck, "meets": meets, "look": lambda game, zombie: int(not zombie.gear)}
