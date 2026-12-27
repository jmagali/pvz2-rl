"""Prospector Zombie: his dynamite throws him to the left end of the lawn, from where he eats his way back to the right."""
from simulation.zombie_rules.shared import has_arrived

# He explodes in the second column from the right
EXPLODES = 7.8
LANDS = 0.1
FLY_TIME = 1.5

# "stage" is 0 with a burning fuse, 1 when he is behind the plants, and 2 when something cold put out the fuse
def act(game, zombie, time):
    if zombie.stage == 0 and has_arrived(zombie, EXPLODES) and zombie.x >= 1:
        zombie.stage, zombie.backward = 1, True
        game.show("blast", zombie.x - 0.2, zombie.row, 1, 1)
        game.throw(zombie, zombie.row, LANDS, FLY_TIME, height=1.6, over_tall=True)
        return True
    return False

def cooled(game, zombie):
    if zombie.stage == 0:
        zombie.stage = 2

def hurt(game, zombie, amount, fire):
    if fire and zombie.stage == 2:
        zombie.stage = 0
    return amount

RULES = {"act": act, "cooled": cooled, "hurt": hurt, "look": lambda game, zombie: zombie.stage}
