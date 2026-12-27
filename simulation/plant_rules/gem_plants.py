"""Special rules of the plants that are bought with gems. See plant_rules/__init__.py."""
import math
from simulation.pieces import to_ticks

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

RULES = {
    "squash": {"act": squash_act},
    "hypnoshroom": {"eaten": hypno_shroom_eaten},
    "peanut": {"act": pea_nut_act, "look": pea_nut_look}
}
