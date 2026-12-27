"""Turquoise Skull Zombie: steals sun for good, and then burns the plants in front of him with a beam."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import plant_ahead, steal_sun

BEAM = 4001
REACH = 4
CHARGE_TIME = 5
# How many more tiles the beam reaches for this much stolen sun. A guess: the wiki only says that it gets longer.
SUN_PER_TILE = 50
# How long he walks on before he charges again, in seconds. A guess.
REST_TIME = 5

# "stage" is 1 while he charges
def act(game, zombie, time):
    zombie.timer = max(zombie.timer - 1, 0)
    if zombie.stage == 0:
        if zombie.timer or zombie.x >= game.cols or plant_ahead(game, zombie, REACH) is None:
            return False
        zombie.stage, zombie.timer, zombie.gear = 1, to_ticks(CHARGE_TIME), 0
    zombie.eating = False
    zombie.gear += steal_sun(game, zombie)
    if zombie.timer == 0:
        reach = REACH + int(zombie.gear // SUN_PER_TILE)
        left = max(zombie.x - reach, 0)
        game.show("turquoise_beam", left, zombie.row, zombie.x - left, 1, 0.8)
        for plant in list(game.grid[zombie.row]):
            if plant is not None and left < plant.col + 1 and plant.col <= zombie.x:
                game.hurt_plant(plant, BEAM)
        zombie.stage, zombie.timer = 0, to_ticks(REST_TIME)
    return True

RULES = {"act": act, "look": lambda game, zombie: zombie.stage}
