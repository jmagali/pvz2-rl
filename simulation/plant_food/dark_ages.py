"""What plant food does to the plants from Dark Ages. See plant_food/__init__.py."""
from simulation.pieces import Projectile, TICK_SECONDS, to_ticks
from simulation.plant_food.shared import barrage, burn, give_sun, wait
from simulation.plant_rules.dark_ages import has_metal, pull_metal

# As old as it has to be for its full size
def grow_and_give_sun(game, plant, food):
    plant.born = min(plant.born, game.ticks - to_ticks(game.plant_types[plant.type]["grow_times"][-1]))
    give_sun(game, plant, food)

# All the others on the lawn join in, and all of them can stay as long as new ones
def spores_from_all(game, plant, food):
    for other in game.plants:
        if other.type == plant.type and other is not plant and not other.fed and not game.is_frozen(other):
            other.fed = True
            game.meals.append([other, spores(game, other, food)])
    return spores(game, plant, food)

def spores(game, plant, food):
    plant.born = game.ticks
    return barrage(game, plant, food["shots"], food["seconds"])

# Blows on its whole row, which also pushes zombies back
def big_fumes(game, plant, food):
    def push(zombie):
        game.push_back(zombie, food["push_speed"] * TICK_SECONDS)
    game.show("fumes", plant.col + 1, plant.row, game.cols - plant.col - 1, 1, food["seconds"])
    yield from burn(game, plant, food["damage"], food["seconds"], (0, 0, game.cols), push)

# The zombie that eats it turns into sun. See sun_bean_eaten in plant_rules.
def stay_boosted(game, plant, food):
    plant.boosted = True

# Pulls the metal off many zombies, and then shoots all of it down its row
def throw_metal(game, plant, food):
    targets = [
        zombie for zombie in game.zombies_in_area(plant.row, plant.col, *food["area"]) if has_metal(game, zombie)
    ][:food["pieces"]]
    for zombie in targets:
        pull_metal(game, plant, zombie)
    yield from wait(0.6)
    for _ in targets:
        x = plant.col + 0.5
        game.projectiles.append(Projectile(plant.type, plant.row, x, food["speed"], food["damage"], 1, x, x, game.cols, plant.row + 0.5))
        yield from wait(0.2)

RULES = {
    "sunshroom": grow_and_give_sun,
    "puffshroom": spores_from_all,
    "fumeshroom": big_fumes,
    "sunbean": stay_boosted,
    "magnetshroom": throw_metal
}
