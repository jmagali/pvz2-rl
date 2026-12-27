"""Special rules of the plants that are bought with gems. See plant_rules/__init__.py."""
import math
from simulation.pieces import TICK_SECONDS, ZOMBIE_WIDTH, to_ticks

# Jumps on a zombie on its own tile or the ones right behind and in front of it. The one furthest behind goes first.
def squash_act(game, plant):
    near = [
        zombie.x for zombie in game.zombies_between(plant.row, plant.col - 1, plant.col + 2) if -1 <= zombie.x - plant.col < 2
    ]
    if near:
        col = min(math.floor(min(near)), game.cols - 1)
        for zombie in game.zombies_in_area(plant.row, col, 0, 0, 0):
            game.damage(zombie, game.plant_types[plant.type]["damage"])
        game.show_area("shockwave", plant.row, col, 0, 0, 0)
        game.lose(plant)

# The zombie that ate it changes sides. Its body is healthy again, but armour that it lost stays gone.
def hypno_shroom_eaten(game, plant, zombie):
    zombie.health = max(zombie.health, game.zombie_types["basic"]["max_health"])
    game.charm(zombie)

# Whether it lost so much health that it shoots half as often
def pea_nut_look(game, plant):
    return int(plant.max_health - plant.health >= game.plant_types[plant.type]["cracks_after"])

def pea_nut_act(game, plant):
    if game.zombies_between(plant.row, plant.col + 0.5, game.cols):
        game.shoot(plant, plant.row, plant.col + 0.5)
        interval = game.plant_types[plant.type]["attack_interval"]
        plant.timer = to_ticks(interval * 2 if pea_nut_look(game, plant) else interval)

def closest_to_house(game):
    zombies = (zombie for zombie in game.zombies if zombie.health > 0 and not zombie.charmed)
    return min(zombies, key=lambda zombie: zombie.x, default=None)

def homing_thistle_act(game, plant):
    target = closest_to_house(game)
    if target is not None:
        stats = game.plant_types[plant.type]
        for projectile in game.shoot(plant, plant.row, plant.col + 0.5):
            projectile.target = target
            projectile.expires = game.ticks + to_ticks(stats["homing_time"])
        plant.timer = to_ticks(stats["attack_interval"])

# Flies straight at its target, over everything else, and looks for another one if something else got it first
def homing_thistle_fly(game, projectile):
    target = projectile.target
    if target.health <= 0 or target.charmed or target not in game.zombies:
        target = projectile.target = closest_to_house(game)
    if target is None or game.ticks >= projectile.expires:
        return False
    
    speed = game.plant_types[projectile.type]["projectile_speed"]
    x, y = target.x + ZOMBIE_WIDTH / 2 - projectile.x, target.row + 0.5 - projectile.y
    distance = math.hypot(x, y)
    if distance <= speed * TICK_SECONDS + ZOMBIE_WIDTH / 2:
        game.strike(projectile, target)
        return False
    projectile.speed, projectile.rise = speed * x / distance, speed * y / distance
    projectile.x += projectile.speed * TICK_SECONDS
    projectile.y += projectile.rise * TICK_SECONDS
    projectile.row = math.floor(projectile.y)
    return True

RULES = {
    "squash": {"act": squash_act},
    "hypnoshroom": {"eaten": hypno_shroom_eaten},
    "peanut": {"act": pea_nut_act, "look": pea_nut_look},
    "homingthistle": {"act": homing_thistle_act, "fly": homing_thistle_fly}
}
