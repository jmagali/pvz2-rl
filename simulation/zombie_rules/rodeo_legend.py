"""Rodeo Legend Zombie: like the Zombie Bull, but he hits the plant hard, and charges again and again."""
from simulation.attributes import SPEEDS
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import throw_new

HIT = 2000
THROW = 4
# How long he walks until he charges again, in seconds
REST_TIME = 6

# "stage" is 1 once his rider is gone
def spawned(game, zombie):
    zombie.pace = SPEEDS["flighty"]

def act(game, zombie, time):
    if zombie.pace is None:
        zombie.timer -= 1
        if zombie.timer <= 0:
            zombie.pace = SPEEDS["flighty"]
    return False

def meets(game, zombie, plant, time):
    if zombie.pace is None or not game.is_in_the_way(zombie, plant):
        return False
    zombie.pace, zombie.timer = None, to_ticks(REST_TIME)
    if zombie.stage == 0:
        zombie.stage = 1
        throw_new(game, zombie, "bull_rider", max(zombie.x - THROW, 0.5), height=1.6)
    game.show("shockwave", plant.col, plant.row, 1, 1, 0.3)
    # Tall plants don't mind the blow
    if not game.plant_types[plant.type]["tall"]:
        game.hurt_plant(plant, HIT)
    return True

RULES = {"spawned": spawned, "act": act, "meets": meets, "look": lambda game, zombie: zombie.stage}
