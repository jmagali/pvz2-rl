"""What plant food does to the plants from Big Wave Beach. See plant_food/__init__.py."""
from simulation.pieces import to_ticks
from simulation.plant_food.shared import column, everyone, giant_shot, pick, wait

# Only throws them while there is something in its row. They bounce on like its other bulbs.
def plasma_bulbs(game, plant, food):
    for _ in range(food["shots"]):
        if game.has_target(plant.row, plant.col + 0.5, game.cols):
            giant_shot(game, plant, food["damage"]).look = 2
        yield from wait(food["seconds"] / food["shots"])
    plant.count, plant.timer = 1, 0

# Two small ones rush down its row, and it stays itself
def small_copies(game, plant, food):
    for zombie in game.zombies_in_area(plant.row, plant.col, 0, 0, 1):
        game.push_back(zombie, food["knockback"])
    for i in range(food["copies"]):
        rush = game.shoot(plant, plant.row, plant.col, projectiles=1)[0]
        rush.damage, rush.speed, rush.targets, rush.look, rush.size = food["damage"], food["speed"], 1000, 1, 0.7
        rush.x -= i * 0.6
        yield from wait(0.3)

# New ones on the tiles next to it, and the ones that are there already are healed
def more_pads(game, plant, food):
    for row, col in ((plant.row - 1, plant.col), (plant.row + 1, plant.col), (plant.row, plant.col - 1), (plant.row, plant.col + 1)):
        if 0 <= row < game.rows and 0 <= col < game.cols:
            pad = game.pads[row][col]
            if pad is not None:
                pad.health = pad.max_health
            elif game.fits(row, col, plant.type):
                game.put(row, col, plant.type)

# Pulls random zombies in the water under. The strongest ones only get hurt.
def pull_under(game, plant, food):
    swimming = [zombie for zombie in everyone(game, grounded=True) if game.is_wet(column(game, zombie))]
    for zombie in pick(game, swimming, food["zombies"]):
        game.damage(zombie, food["damage"] if game.zombie_types[zombie.name]["smash"] else zombie.health)
        game.show("splash", zombie.x - 0.2, zombie.row, 1, 1)

# Bananas for zombies that are picked at random, which can be the same one twice. Then it has to load again.
def bananas(game, plant, food):
    targets = everyone(game)
    if targets:
        for i in game.rng.integers(len(targets), size=food["shots"]):
            game.plant_types[plant.type]["aimed"](game, plant, targets[i].row, column(game, targets[i]))
    plant.timer = to_ticks(game.plant_types[plant.type]["attack_interval"])

RULES = {
    "bananalauncher": bananas,
    "bowlingbulb": plasma_bulbs,
    "guacodile": small_copies,
    "lilypad": more_pads,
    "tanglekelp": pull_under
}
