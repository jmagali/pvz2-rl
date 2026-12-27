"""Special rules of the plants from Lost City. See plant_rules/__init__.py."""
from simulation.pieces import TICK_SECONDS, to_ticks

# Which third of the lawn it stands in: 0 on the left, 1 in the middle and 2 on the right
def red_stinger_place(game, plant):
    return plant.col * 3 // game.cols

def red_stinger_placed(game, plant, before):
    plant.health = plant.max_health = game.plant_types[plant.type]["health_by_place"][red_stinger_place(game, plant)]

# The further to the right it is, the less it shoots
def red_stinger_act(game, plant):
    stats, place = game.plant_types[plant.type], red_stinger_place(game, plant)
    petals, x = stats["projectiles_by_place"][place], plant.col + 0.5
    if petals and game.has_target(plant.row, x, game.cols):
        for petal in game.shoot(plant, plant.row, x, projectiles=petals):
            petal.damage = stats["damage_by_place"][place]
        plant.timer = to_ticks(stats["attack_interval"])

# Its seed bounces on to the next zombie in the lane, and gets weaker every time
def akee_hit(game, projectile, zombie):
    stats = game.plant_types[projectile.type]
    if len(projectile.hit) > stats["bounces"]:
        return
    behind = [
        other for other in game.zombies_between(zombie.row, zombie.x, zombie.x + stats["bounce_reach"])
        if other.x >= zombie.x and other not in projectile.hit
    ]
    if behind:
        projectile.targets = 1
        # A giant one from plant food loses more
        projectile.damage -= stats["plant_food"]["bounce_damage_lost"] if projectile.size > 1 else stats["bounce_damage_lost"]
        # The next arc goes from here to there
        projectile.home, projectile.aim = projectile.x, min(other.x for other in behind)

# Its spikes hurt every zombie for as long as it eats, and more with the armor from plant food. The damage is per second.
def endurian_bitten(game, plant, zombie):
    stats = game.plant_types[plant.type]
    game.damage(zombie, (stats["plant_food"] if plant.armor else stats)["damage_when_bitten"] * TICK_SECONDS)

# Used up by the first zombie that touches it. Its scent slows down all zombies around it.
def stallia_stepped_on(game, plant, zombie):
    stats = game.plant_types[plant.type]
    for near in game.zombies_in_area(plant.row, plant.col, *stats["area"]):
        game.slow(near, stats["slow_time"])
    game.show_area("fumes", plant.row, plant.col, *stats["area"])
    game.lose(plant)
    return True

def gold_leaf_fits(game, row, col):
    return game.is_free(row, col) and not game.has_patch("gold", row, col)

# Used up at once, and its tile stays gold for the rest of the level
def gold_leaf_placed(game, plant, before):
    game.lose(plant)
    game.cover("gold", plant.row, plant.col, plant.type)

# Gives sun when something was just planted on it, and again after every interval for as long as that plant stands there
# and isn't in ice
def gold_lies(game, patch):
    plant = game.grid[patch.row][patch.col]
    if plant is None or game.is_frozen(plant):
        return
    stats = game.plant_types[patch.type]
    # This runs for the first time one tick after planting
    if (game.ticks - 1 - plant.born) % to_ticks(stats["gold_interval"]) == 0:
        game.make_sun(stats["gold_sun"], patch.col + 0.5, patch.row + 0.4)

RULES = {
    "redstinger": {"placed": red_stinger_placed, "act": red_stinger_act, "look": red_stinger_place},
    "akee": {"hit": akee_hit},
    "endurian": {"bitten": endurian_bitten},
    "stallia": {"stepped_on": stallia_stepped_on},
    "goldleaf": {"fits": gold_leaf_fits, "placed": gold_leaf_placed, "lies": gold_lies}
}
