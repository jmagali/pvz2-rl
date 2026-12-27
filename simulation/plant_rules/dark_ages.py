"""Special rules of the plants from Dark Ages. See plant_rules/__init__.py."""
import math
from simulation.pieces import Projectile, TICK_SECONDS, ZOMBIE_WIDTH, to_ticks

# How long a bucket flies to Magnet-shroom, in seconds. Only changes how it looks.
PULL_SECONDS = 0.5

# How often it has grown: 0 is small and 2 is as big as it gets
def sun_shroom_size(game, plant):
    age = game.age(plant)
    return sum(age >= time for time in game.plant_types[plant.type]["grow_times"])

def sun_shroom_makes(game, plant):
    stats = game.plant_types[plant.type]
    return (stats["sun_amount"], *stats["grown_sun_amounts"])[sun_shroom_size(game, plant)]

# The zombie that ate it drops sun whenever it is hurt
def sun_bean_eaten(game, plant, zombie):
    stats = game.plant_types[plant.type]
    # With plant food, it burns up at once and gives sun for all the health it had left
    if plant.boosted:
        game.make_sun(round(zombie.health * stats["plant_food"]["sun_per_health"]), zombie.x + ZOMBIE_WIDTH / 2, zombie.row + 0.4)
        game.damage(zombie, zombie.health)
        return
    game.fill_with_sun(zombie, stats["sun_per_damage"], stats["most_sun"])

# A bucket is gone once a zombie has less health than the ordinary one that Magnet-shroom would leave behind
def has_metal(game, zombie):
    stats = game.zombie_types[zombie.name]
    if not stats["metal"] or zombie.shielded:
        return False
    # Other metal than armour is either there or not
    if stats["unmetal"]:
        return zombie.gear > 0
    return stats["without_metal"] == "" or zombie.health > game.zombie_types[stats["without_metal"] or "basic"]["max_health"]

# Pulls the metal off the closest zombie in range that still has it, which leaves an ordinary zombie
def magnet_shroom_act(game, plant):
    stats = game.plant_types[plant.type]

    x, y = plant.col + 0.5, plant.row + 0.5
    metal = [zombie for zombie in game.zombies_in_area(plant.row, plant.col, *stats["area"]) if has_metal(game, zombie)]
    if not metal:
        return
    pull_metal(game, plant, min(metal, key=lambda zombie: math.hypot(zombie.x + ZOMBIE_WIDTH / 2 - x, zombie.row + 0.5 - y)))
    plant.timer = to_ticks(stats["sleep_time"])

def pull_metal(game, plant, target):
    rules = game.zombie_types[target.name]
    if rules["unmetal"]:
        rules["unmetal"](game, target)
    elif rules["without_metal"] == "":
        game.damage(target, target.health)
    else:
        game.turn_into(target, rules["without_metal"] or game.plant_types[plant.type]["leaves_behind"])
    
    # The bucket flies to the magnet, but only for show
    x, start = plant.col + 0.5, target.x + ZOMBIE_WIDTH / 2
    speed, rise = (x - start) / PULL_SECONDS, (plant.row - target.row) / PULL_SECONDS
    game.projectiles.append(Projectile(plant.type, target.row, start, speed, 0, 0, start, x, x, target.row + 0.3, rise))

def bucket_fly(game, projectile):
    # With plant food it is thrown at zombies instead, and hits the first one
    if projectile.damage:
        start = projectile.x
        projectile.x += projectile.speed * TICK_SECONDS
        target = min(game.zombies_between(projectile.row, start, projectile.x), key=lambda zombie: zombie.x, default=None)
        if target:
            game.strike(projectile, target)
        return target is None and projectile.x < projectile.end
    projectile.x += projectile.speed * TICK_SECONDS
    projectile.y += projectile.rise * TICK_SECONDS
    return (projectile.end - projectile.x) * projectile.speed > 0

# It is smaller than other plants, so its spores leave lower. This only changes how it looks.
def puff_shroom_shot(game, plant, projectile):
    projectile.y += 0.2

RULES = {
    "sunshroom": {"makes": sun_shroom_makes, "look": sun_shroom_size},
    "sunbean": {"eaten": sun_bean_eaten},
    "magnetshroom": {"act": magnet_shroom_act, "fly": bucket_fly},
    "puffshroom": {"shot": puff_shroom_shot}
}
