"""What plant food does to the plants from Lost City. See plant_food/__init__.py."""
from simulation.plant_food.shared import GIANT, burn, everyone, give_armor

def laser(game, plant, food):
    game.show("beam", plant.col + 0.5, plant.row, game.cols - plant.col - 0.5, 1, food["seconds"])
    yield from burn(game, plant, food["damage"], food["seconds"], (0, 0, game.cols), lambda zombie: game.slow(zombie, food["slow_time"]))

# One for the first zombie in every row. They bounce like its other seeds, but lose more with every bounce.
def big_seeds(game, plant, food):
    for row in range(game.rows):
        if game.zombies_between(row, plant.col + 0.5, game.cols):
            seed = game.shoot(plant, row, plant.col + 0.5, projectiles=1)[0]
            seed.damage, seed.size = food["damage"], GIANT

def slow_all(game, plant, food):
    for zombie in everyone(game):
        game.slow(zombie, food["slow_time"])
    game.show("fumes", 0, 0, game.cols, game.rows)

RULES = {
    "redstinger": laser,
    "akee": big_seeds,
    "endurian": give_armor,
    "stallia": slow_all
}
