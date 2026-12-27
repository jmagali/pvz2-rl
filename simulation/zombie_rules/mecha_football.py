"""Mecha-Football Zombie: pushes the plants in front of it one tile back, and the last one off the lawn."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import shove

# To the plants it can't push
TACKLE = 400
# How long it takes to push once, in seconds. A guess.
PUSH_TIME = 1

# The plants that touch each other from here on to the left all move together
def meets(game, zombie, plant, time):
    if not game.is_in_the_way(zombie, plant):
        return False
    zombie.eating = True
    zombie.swing += time
    if zombie.swing < PUSH_TIME - 0.01:
        return True
    zombie.swing = 0
    line = []
    for col in range(plant.col, -1, -1):
        other = game.grid[plant.row][col]
        if other is None:
            break
        line.append(other)
    if not line or any(game.plant_types[other.type]["spiky"] or (other.row, other.col) in game.ice for other in line):
        game.hurt_plant(plant, TACKLE)
        return True
    for other in reversed(line):
        col = other.col - 1
        shove(game, other, col if col >= 0 and game.is_free(other.row, col) else None)
    return True

RULES = {"meets": meets}
