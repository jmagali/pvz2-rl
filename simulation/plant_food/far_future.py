"""What plant food does to the plants from Far Future. See plant_food/__init__.py."""
from simulation.pieces import TICK_SECONDS, to_ticks
from simulation.plant_food.shared import wait

def big_laser(game, plant, food):
    yield from wait(food["seconds"])
    for zombie in game.zombies_between(plant.row, plant.col + 0.5, game.cols):
        game.damage(zombie, food["damage"])
    game.damage_obstacles(plant.row, plant.col, 0, 0, game.cols, food["damage"])
    game.show("beam", plant.col + 0.5, plant.row, game.cols - plant.col - 0.5, 1)

# Rolls down its row and takes everything with it. Only a Gargantuar or a big machine stops it, which gets a lot of damage.
def plasma_ball(game, plant, food):
    yield from wait(food["seconds"])
    # It has to load again, and can already be hurt while the ball is still rolling
    plant.timer = to_ticks(game.plant_types[plant.type]["attack_interval"])
    game.let_run(roll(game, plant, food))

def roll(game, plant, food):
    x = plant.col + 0.5
    while x < game.cols:
        x += food["speed"] * TICK_SECONDS
        game.show("rolling_shot", x - 0.5, plant.row, 1, 1, 0.1).type = plant.type
        for zombie in sorted(game.zombies_between(plant.row, x - food["speed"] * TICK_SECONDS, x), key=lambda zombie: zombie.x):
            if game.zombie_types[zombie.name]["smash"] or zombie.name in food["stops_at"]:
                game.damage(zombie, food["damage"])
                return
            game.damage(zombie, zombie.health)
        for obstacle in game.obstacles_between(plant.row, x - food["speed"] * TICK_SECONDS, x):
            game.damage_obstacle(obstacle, obstacle.health)
        yield

def force_field(game, plant, food):
    game.add_field(plant.col, food["field_health"], food["field_blows"])

RULES = {
    "laserbean": big_laser,
    "citron": plasma_ball,
    "infinut": force_field
}
