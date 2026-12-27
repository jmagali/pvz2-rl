"""Zombie Parrot: flies to a random plant, takes hold of it, and carries it away after 5 seconds."""
from simulation.pieces import to_ticks

GRAB_TIME = 5
FLY_TIME = 1

# "stage" is what it does: 0 for looking for a plant, 1 for pulling at it, and 2 for flying back with it
def act(game, zombie, time):
    owner = zombie.owner
    if zombie.stage == 0:
        # The ones that it could carry
        plants = [plant for plant in game.plants if (plant.row, plant.col) not in game.ice]
        if not plants:
            return fly_back(game, zombie, owner)
        plant = plants[int(game.rng.integers(len(plants)))]
        zombie.load, zombie.stage, zombie.timer = [plant], 1, to_ticks(GRAB_TIME)
        game.throw(zombie, plant.row, plant.col + 0.2, FLY_TIME, height=0.6, over_tall=True)
        return True
    if zombie.stage == 2:
        rest(zombie, owner)
        return True
    plant = zombie.load[0]
    if game.grid[plant.row][plant.col] is not plant:
        return fly_back(game, zombie, owner)
    zombie.timer -= 1
    if zombie.timer <= 0:
        game.lose(plant)
        game.plants_lost += 1
        return fly_back(game, zombie, owner)
    return True

def fly_back(game, zombie, owner):
    zombie.stage = 2
    if owner is None or owner.health <= 0 or owner.charmed:
        rest(zombie, None)
    else:
        game.throw(zombie, owner.row, owner.x, FLY_TIME, height=0.6, over_tall=True)
    return True

# Sits down on the captain's shoulder again. Without a captain, it is gone for good.
def rest(zombie, owner):
    if owner is not None and owner.health > 0:
        owner.gear = zombie.health
    zombie.health = 0

def buttered(game, zombie):
    game.damage(zombie, zombie.health)

RULES = {"act": act, "buttered": buttered, "look": lambda game, zombie: zombie.stage}
