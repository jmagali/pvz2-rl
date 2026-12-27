"""What plant food does to the plants from Frostbite Caves. See plant_food/__init__.py."""
from simulation.plant_food.shared import GIANT, everyone, hit_with_splash, pick, rain, wait
from simulation.plant_rules.frostbite_caves import shoot_diagonal

def giant_peppers(game, plant, food):
    targets = pick(game, everyone(game) or list(game.obstacles), food["shots"])
    return rain(game, plant, targets, lambda target: hit_with_splash(game, plant, target, food["damage"], food["splash"]))

# Gets its leaves back, and throws away everything in front of it, also in the rows next to it
def big_throw(game, plant, food):
    plant.count = game.plant_types[plant.type]["max_count"]
    for zombie in game.zombies_in_area(plant.row, plant.col, *food["area"]):
        game.damage(zombie, food["damage"])
        game.push_back(zombie, game.plant_types[plant.type]["knockback"])
    game.show_area("shockwave", plant.row, plant.col, *food["area"])

def big_gas(game, plant, food):
    for zombie in game.zombies_in_area(plant.row, plant.col, *food["area"]):
        game.stun(zombie, food["stun_time"])
    game.show_area("gas", plant.row, plant.col, *food["area"])

# One after another into the four directions, until all are gone
def giant_rotobagas(game, plant, food):
    for i in range(food["shots"]):
        shot = shoot_diagonal(game, plant, (1, 1, -1, -1)[i % 4], (-1, 1, 1, -1)[i % 4], 1)[0]
        shot.damage, shot.size = food["damage"], GIANT
        yield from wait(food["seconds"] / food["shots"])

RULES = {
    "pepperpult": giant_peppers,
    "chardguard": big_throw,
    "stunion": big_gas,
    "rotobaga": giant_rotobagas
}
