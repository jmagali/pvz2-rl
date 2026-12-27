"""What plant food does to the plants that are bought with gems. See plant_food/__init__.py."""
import math
from simulation.pieces import to_ticks
from simulation.plant_food.shared import burn, everyone, gatling, pick, wait
from simulation.plant_rules.gem_plants import kiwibeast_push, shrink

# Jumps on the tiles with the most health on them, and then back on its own
def three_jumps(game, plant, food):
    def smash(row, col):
        for zombie in game.zombies_in_area(row, col, 0, 0, 0):
            game.damage(zombie, game.plant_types[plant.type]["damage"])
        game.show_area("shockwave", row, col, 0, 0, 0)
    health = {}
    for zombie in everyone(game, grounded=True):
        tile = zombie.row, min(max(math.floor(zombie.x), 0), game.cols - 1)
        health[tile] = health.get(tile, 0) + zombie.health
    for tile in sorted(health, key=health.get, reverse=True)[:food["jumps"]]:
        smash(*tile)
        yield from wait(food["jump_time"])
    smash(plant.row, plant.col)

# The zombie that eats it becomes a Gargantuar. See hypno_shroom_eaten in plant_rules.
def stay_boosted(game, plant, food):
    plant.boosted = True

def peas_and_helmet(game, plant, food):
    plant.armor = food["armor"]
    yield from gatling(game, plant, food)

# Needles that each follow a random zombie
def many_needles(game, plant, food):
    for _ in range(food["shots"]):
        for target in pick(game, everyone(game), 1):
            needle = game.shoot(plant, plant.row, plant.col + 0.5, projectiles=1)[0]
            needle.damage, needle.target, needle.size = food["damage"], target, 1.4
            needle.expires = game.ticks + to_ticks(game.plant_types[plant.type]["homing_time"])
        yield from wait(food["seconds"] / food["shots"])

# It can also stay as long as a new one after that
def big_haunt(game, plant, food):
    plant.count = game.plant_types[plant.type]["count"]
    game.show_area("gas", plant.row, plant.col, *food["area"], seconds=food["seconds"])
    yield from burn(game, plant, food["damage"], food["seconds"], food["area"])

def pull_all(game, plant, food):
    for zombie in game.zombies_in_area(plant.row, plant.col, *food["area"]):
        if zombie.row != plant.row:
            game.move_row(zombie, plant.row)
    game.show_area("shockwave", plant.row, plant.col, *food["area"])

def sap_everywhere(game, plant, food):
    tiles = [(row, col) for row in range(game.rows) for col in range(game.cols)]
    for row, col in pick(game, tiles, food["puddles"]):
        game.cover("sap", row, col, plant.type, food["sap_time"])

def fire_trail(game, plant, food):
    for _ in range(food["hits"]):
        for zombie in game.zombies_between(plant.row, plant.col + 0.5, game.cols):
            game.damage(zombie, food["damage"], thaws=True)
        game.damage_obstacles(plant.row, plant.col, 0, 0, game.cols, food["damage"])
        game.show("flames", plant.col + 1, plant.row, game.cols - plant.col - 1, 1, 0.45)
        yield from wait(food["seconds"] / food["hits"])

# Burning ground on all tiles in front of it. Plants can still go there. See lava_guava_lies in plant_rules.
def fissure(game, plant, food):
    for col in range(plant.col + 1, game.cols):
        game.cover("fissure", plant.row, col, plant.type, food["seconds"])

def shrink_all(game, plant, food):
    shrink(game, plant, everyone(game))
    game.show("shockwave", 0, 0, game.cols, game.rows)

# Its own shocks and its fences stay stronger. See electric_currant_act in plant_rules.
def grow_and_stomp(game, plant, food):
    stages = len(game.plant_types[plant.type]["stages"])
    if plant.count < stages:
        plant.count = stages
        kiwibeast_push(game, plant)
    for _ in range(food["waves"]):
        for zombie in game.zombies_in_area(plant.row, plant.col, 1, 1, 1):
            game.damage(zombie, food["damage"])
        game.damage_obstacles(plant.row, plant.col, 1, 1, 1, food["damage"])
        game.show_area("shockwave", plant.row, plant.col, 1, 1, 1)
        yield from wait(food["seconds"] / food["waves"])

RULES = {
    "squash": three_jumps,
    "hypnoshroom": stay_boosted,
    "peanut": peas_and_helmet,
    "homingthistle": many_needles,
    "ghostpepper": big_haunt,
    "sweetpotato": pull_all,
    "sapfling": sap_everywhere,
    "firepeashooter": fire_trail,
    "lavaguava": fissure,
    "shrinkingviolet": shrink_all,
    "electriccurrant": stay_boosted,
    "kiwibeast": grow_and_stomp
}
