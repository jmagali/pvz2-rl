"""What plant food does to the plants from Ancient Egypt. See plant_food/__init__.py."""
from simulation.plant_food.shared import burn, everyone, gatling, give_sun, wait

# Boomerangs in a plus shape: along its whole row and column. Each hits everything on its way out and back again.
def boomerangs(game, plant, food):
    for i in range(food["throws"]):
        if i == 0:
            game.show("flying_shots", 0, plant.row, game.cols, 1, food["seconds"]).type = plant.type
            game.show("flying_shots", plant.col, 0, 1, game.rows, food["seconds"]).type = plant.type
        for row in range(game.rows):
            cols = (0, plant.col, game.cols) if row == plant.row else (0, 0, 0)
            for zombie in game.zombies_in_area(row, plant.col, *cols):
                game.damage(zombie, 2 * food["damage"])
            game.damage_obstacles(row, plant.col, *cols, 2 * food["damage"])
        yield from wait(food["seconds"] / food["throws"])

def punches(game, plant, food):
    game.show_area("shockwave", plant.row, plant.col, *food["area"], seconds=food["seconds"])
    yield from burn(game, plant, food["damage"], food["seconds"], food["area"])

# Zombies in the air don't notice
def freeze_all(game, plant, food):
    for zombie in everyone(game, grounded=True):
        game.freeze(zombie, food["freeze_time"])
    game.show("frost_flash", 0, 0, game.cols, game.rows, 0.8)

RULES = {
    "repeater": gatling,
    "bloomerang": boomerangs,
    "bonkchoy": punches,
    "iceberglettuce": freeze_all,
    "twinsunflower": give_sun
}
