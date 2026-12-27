"""Special rules of the plants from Lost City. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# Which third of the lawn it stands in: 0 on the left, 1 in the middle and 2 on the right
def red_stinger_place(game, plant):
    return plant.col * 3 // game.cols

def red_stinger_placed(game, plant, before):
    plant.health = plant.max_health = game.plant_types[plant.type]["health_by_place"][red_stinger_place(game, plant)]

# The further to the right it is, the less it shoots
def red_stinger_act(game, plant):
    stats, place = game.plant_types[plant.type], red_stinger_place(game, plant)
    petals, x = stats["projectiles_by_place"][place], plant.col + 0.5
    if petals and game.zombies_between(plant.row, x, game.cols):
        for petal in game.shoot(plant, plant.row, x, projectiles=petals):
            petal.damage = stats["damage_by_place"][place]
        plant.timer = to_ticks(stats["attack_interval"])

RULES = {
    "redstinger": {"placed": red_stinger_placed, "act": red_stinger_act, "look": red_stinger_place}
}
