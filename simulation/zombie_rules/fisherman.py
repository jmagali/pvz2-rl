"""Fisherman Zombie: stays at the right edge and pulls plants towards him, until he can throw them off the lawn."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import has_arrived, shove

STANDS = 8.1
# How often he casts his line, in seconds. A guess.
CAST_TIME = 5

def act(game, zombie, time):
    if not has_arrived(zombie, STANDS):
        return False
    zombie.eating = False
    zombie.timer += 1
    if zombie.timer < to_ticks(CAST_TIME):
        return True
    # The closest one, which is the one furthest to the right
    plant = next((plant for plant in reversed(game.grid[zombie.row]) if plant is not None and (plant.row, plant.col) not in game.ice), None)
    if plant is None:
        return True
    zombie.timer = 0
    game.show("fishing_line", zombie.x + 0.1, zombie.row + 0.3, plant.col + 0.4 - zombie.x, 0.2, 0.6)
    col = plant.col + 1
    # Next to him it goes off the lawn, and so does one that can't stand on the next tile, such as in water
    shove(game, plant, col if col < int(STANDS) and game.is_free(plant.row, col) and game.can_stand(plant.row, col, plant.type) else None)
    return True

RULES = {"act": act}
