"""What plant food does to the plants from Pirate Seas. See plant_food/__init__.py."""
import math
from simulation.pieces import TICK_SECONDS, to_ticks
from simulation.plant_food.shared import barrage, bombard, everyone, spikes, spread, wait

def butter_for_all(game, plant, food):
    return bombard(game, plant, food, lambda zombie: game.stun(zombie, food["stun_time"], butter=True))

def big_fire(game, plant, food):
    yield from wait(food["seconds"])
    for zombie in game.zombies_in_area(plant.row, plant.col, *food["area"]):
        game.damage(zombie, food["damage"], thaws=True)
    game.damage_obstacles(plant.row, plant.col, *food["area"], food["damage"])
    game.show_area("flames", plant.row, plant.col, *food["area"])

# It also wakes up
def big_bounce(game, plant, food):
    plant.timer = 0
    for zombie in everyone(game):
        game.push_back(zombie, food["knockback"])
    game.show("shockwave", 0, 0, game.cols, game.rows)

# One stream goes straight ahead. The other two turn from there to straight up and straight down.
def three_streams(game, plant, food):
    speed = game.plant_types[plant.type]["projectile_speed"]
    ahead, turned = barrage(game, plant, food["shots"], food["seconds"]), 0
    for number in spread(food["shots"], food["seconds"]):
        next(ahead, None)
        for i in range(number):
            angle = math.radians(90 * turned / max(food["shots"] - 1, 1))
            turned += 1
            for down in (-1, 1):
                pea = game.shoot(plant, plant.row, plant.col + 0.5, projectiles=1)[0]
                pea.speed, pea.rise = max(speed * math.cos(angle), 0.01), down * speed * math.sin(angle)
        yield

# Rolls down its row and takes all zombies along to the right edge, where it explodes. A grave or ice sets it off earlier.
def giant_coconut(game, plant, food):
    x = plant.col + 0.5
    while x < game.cols and not game.obstacles_between(plant.row, x, x + 0.5):
        x += food["speed"] * TICK_SECONDS
        game.show("rolling_shot", x - 0.5, plant.row, 1, 1, 0.1).type = plant.type
        for zombie in game.zombies_between(plant.row, x - 1, x):
            game.push_back(zombie, x - zombie.x)
        yield
    plant.timer = to_ticks(game.plant_types[plant.type]["attack_interval"])
    col = min(int(x), game.cols - 1)
    for zombie in game.zombies_in_area(plant.row, col, 1, 1, 1):
        game.damage(zombie, food["damage"])
    game.damage_obstacles(plant.row, col, 1, 1, 1, food["damage"])
    game.show_area("blast", plant.row, col, 1, 1, 1)

RULES = {
    "kernelpult": butter_for_all,
    "snapdragon": big_fire,
    "spikeweed": spikes,
    "springbean": big_bounce,
    "threepeater": three_streams,
    "spikerock": spikes,
    "coconutcannon": giant_coconut
}
