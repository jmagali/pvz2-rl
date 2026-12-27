"""Snorkel Zombie: dives below straight shots in the water, and comes up to eat."""

def act(game, zombie, time):
    plant = game.plant_at(zombie.row, zombie.x)
    zombie.submerged = zombie.x < game.cols and game.is_wet(int(zombie.x)) and (plant is None or not game.is_in_the_way(zombie, plant))
    return False

def held(game, zombie):
    zombie.submerged = False

RULES = {"act": act, "held": held}
