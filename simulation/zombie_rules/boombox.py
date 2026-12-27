"""Boombox Zombie: plays a ballad in the sixth column, which stops almost all plants on the lawn for a while."""
from simulation.pieces import to_ticks

PLAYS_AT = 5.9
BALLAD_TIME = 8
AWAKE = ("phatbeet",)

# "stage" is 1 from the ballad on. Plants that are planted later are not affected.
def act(game, zombie, time):
    if zombie.stage == 0 and zombie.x <= PLAYS_AT:
        zombie.stage, zombie.timer = 1, to_ticks(BALLAD_TIME)
        for plant in game.plants:
            rules = game.plant_types[plant.type]
            if rules["blocks_zombies"] and not rules["single_use"] and game.plant_names[plant.type] not in AWAKE:
                game.lull(plant, BALLAD_TIME)
        game.show("music", 0, 0, game.cols, game.rows, 1.5)
    if zombie.timer:
        zombie.timer -= 1
        zombie.eating = False
        return True
    return False

RULES = {"act": act, "look": lambda game, zombie: int(zombie.timer > 0)}
