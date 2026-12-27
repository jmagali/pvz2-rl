"""Punk Zombie: while punk plays, he kicks plants back to the next free tile, or off the lawn."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import free_tile, is_due, shove

# How long he needs for a kick, in seconds. A guess.
KICK_TIME = 1
# These stay where they are, besides plants with spikes
CANNOT_KICK = ("ghostpepper",)

def act(game, zombie, time):
    is_due(zombie)
    return False

def meets(game, zombie, plant, time):
    if not game.plays("punk") or not game.is_in_the_way(zombie, plant) or game.grid[plant.row][plant.col] is not plant:
        return False
    if game.plant_types[plant.type]["spiky"] or game.plant_names[plant.type] in CANNOT_KICK or (plant.row, plant.col) in game.ice:
        return False
    zombie.eating = False
    if zombie.timer == 0:
        zombie.timer = to_ticks(KICK_TIME)
        shove(game, plant, free_tile(game, plant, range(plant.col - 1, -1, -1)))
    return True

RULES = {"act": act, "meets": meets}
