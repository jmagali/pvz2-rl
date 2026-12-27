"""All-Star Zombie: runs into the first plant with full force. He also kicks Super-Fan Imps over the plants."""
from simulation.attributes import SPEEDS

TACKLE = 1500
# The columns he kicks the imps to, counted from 0
KICKS_TO = 0, 2

def spawned(game, zombie):
    zombie.pace = SPEEDS["flighty"]

def act(game, zombie, time):
    for imp in list(game.in_row[zombie.row]):
        if imp.name == "super_fan_imp" and imp.health > 0 and not imp.charmed and 0 <= zombie.x - imp.x <= 0.6 and imp.x > 3:
            game.throw(imp, zombie.row, int(game.rng.integers(KICKS_TO[0], KICKS_TO[1] + 1)) + 0.3, 1.2, height=1.6)
    return False

def meets(game, zombie, plant, time):
    if zombie.stage or not game.is_in_the_way(zombie, plant):
        return False
    zombie.stage, zombie.pace = 1, None
    game.show("shockwave", plant.col, plant.row, 1, 1, 0.3)
    game.hurt_plant(plant, TACKLE)
    return True

RULES = {"spawned": spawned, "act": act, "meets": meets, "look": lambda game, zombie: zombie.stage}
