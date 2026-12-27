"""Special rules of the plants that are bought with gems. See plant_rules/__init__.py."""
import math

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

RULES = {
    "squash": {"act": squash_act},
    "hypnoshroom": {"eaten": hypno_shroom_eaten}
}
