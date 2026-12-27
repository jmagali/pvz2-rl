"""Gargantuar Prime: smashes twice as fast, burns the plants in its row with laser eyes, and launches a Bug Bot Imp."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import gargantuar

LASER_TIME = 12.5
LASER = 1000
# How many tiles in front of it the laser reaches. A guess.
REACH = 5

BASE = gargantuar("bug_bot_imp")

def act(game, zombie, time):
    zombie.timer += 1
    if zombie.timer >= to_ticks(LASER_TIME):
        targets = [
            plant for plant in game.grid[zombie.row] if plant is not None and zombie.x - REACH <= plant.col + 0.5 and plant.col <= zombie.x
        ]
        if targets:
            zombie.timer = 0
            left = max(zombie.x - REACH, 0)
            game.show("beam", left, zombie.row, zombie.x - left, 1, 1)
            for plant in targets:
                game.hurt_plant(plant, LASER)
    return BASE["act"](game, zombie, time)

RULES = BASE | {"act": act}
