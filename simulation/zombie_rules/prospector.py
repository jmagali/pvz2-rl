"""Prospector Zombie: his dynamite throws him to the left end of the lawn, from where he eats his way back to the right."""
from simulation.zombie_rules.shared import has_arrived

# He explodes in the second column from the right
EXPLODES = 7.8
LANDS = 0.1
FLY_TIME = 1.5

# "stage" is 0 with a burning fuse, 1 when he is behind the plants, and 2 when something cold put out the fuse
def act(game, zombie, time):
    if zombie.stage == 0 and has_arrived(zombie, EXPLODES) and zombie.x >= 1:
        zombie.stage = 1
        game.show("blast", zombie.x - 0.2, zombie.row, 1, 1)
        game.throw(zombie, zombie.row, LANDS, FLY_TIME, height=1.6, over_tall=True)
        return True
    if zombie.stage != 1:
        return False
    # His front is on the other side now
    plant = game.plant_at(zombie.row, zombie.x + 0.6)
    if plant is not None and game.eat(zombie, plant, time):
        return True
    zombie.eating = False
    zombie.x += game.speed_of(zombie) * time
    if zombie.x > game.cols:
        # He has left the lawn
        zombie.health = 0
    return True

def cooled(game, zombie):
    if zombie.stage == 0:
        zombie.stage = 2

def hurt(game, zombie, amount, fire):
    if fire and zombie.stage == 2:
        zombie.stage = 0
    return amount

RULES = {"act": act, "cooled": cooled, "hurt": hurt, "look": lambda game, zombie: zombie.stage}
