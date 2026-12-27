"""Special rules of the plants from Modern Day. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# They help each other: every one next to a Moonflower gives it more sun, and a Moonflower gives the others power
SHADOW_PLANTS = ("moonflower", "nightshade", "shadowshroom", "dusklobber", "grimrose")

# How many of the 8 tiles around a plant have one of these plants, without those in ice
def count_around(game, plant, names):
    around = [
        game.grid[row][col] for row in game.rows_near(plant.row, 1)
        for col in range(max(plant.col - 1, 0), min(plant.col + 2, game.cols))
    ]
    return sum(
        other is not None and other is not plant and game.plant_names[other.type] in names and not game.is_frozen(other)
        for other in around
    )

def has_power(game, plant):
    return count_around(game, plant, ("moonflower",)) > 0

def moonflower_makes(game, plant):
    stats = game.plant_types[plant.type]
    return min(stats["sun_amount"] + stats["extra_sun"] * count_around(game, plant, SHADOW_PLANTS), stats["max_sun"])

# Every attack costs a leaf. With power it can also throw them, and they grow back.
def nightshade_act(game, plant):
    stats = game.plant_types[plant.type]
    power = has_power(game, plant)
    if not power or plant.count == stats["max_count"]:
        plant.since = game.ticks
    # This isn't called while it recovers from an attack, so more time than one leaf needs can have passed
    while plant.count < stats["max_count"] and game.ticks - plant.since >= to_ticks(stats["leaf_time"]):
        plant.since += to_ticks(stats["leaf_time"])
        plant.count += 1
    if plant.count == 0:
        return
    
    # Plant food makes both attacks stronger for good
    strength = stats["plant_food"] if plant.boosted else stats
    near = game.zombies_in_area(plant.row, plant.col, *stats["area"])
    x = plant.col + 0.5
    if near:
        for zombie in near:
            game.damage(zombie, strength["slap_damage"] if plant.boosted else stats["damage"])
        game.show("swipe", x, plant.row, 1.5, 1, seconds=0.3)
    elif power and game.has_target(plant.row, x, game.cols):
        for leaf in game.shoot(plant, plant.row, x):
            leaf.damage = strength["thrown_damage"]
    else:
        return
    plant.count -= 1
    plant.timer = to_ticks(stats["attack_interval"])

# The number of leaves it has lost
def nightshade_look(game, plant):
    return game.plant_types[plant.type]["max_count"] - plant.count

# Poisons the zombie that ate it. With power, the poison goes on to others when that zombie dies.
def shadow_shroom_eaten(game, plant, zombie):
    stats = game.plant_types[plant.type]
    game.poison(zombie, stats["poison_time"], stats["poison_damage"])
    zombie.contagious = zombie.contagious or has_power(game, plant)

# With power it also throws at zombies in the rows next to its own
def dusk_lobber_act(game, plant):
    x = plant.col + 0.5
    rows = [
        row for row in game.rows_near(plant.row, int(has_power(game, plant))) if game.has_target(row, x, game.cols)
    ]
    for row in rows:
        game.shoot(plant, row, x)
    if rows:
        plant.timer = to_ticks(game.plant_types[plant.type]["attack_interval"])

# Drags the strongest zombie in its row into the ground. "count" is how many it already took: one is all, or three with power.
def grimrose_act(game, plant):
    stats = game.plant_types[plant.type]
    most = stats["max_count"] if has_power(game, plant) else 1
    row = [zombie for zombie in game.zombies_between(plant.row, 0, game.cols) if not game.zombie_types[zombie.name]["thing"]]
    if row and plant.count < most:
        target = max(row, key=lambda zombie: (zombie.health, -zombie.x))
        game.show("shockwave", target.x - 0.2, plant.row, 1, 1)
        game.damage(target, target.health)
        plant.count += 1
        plant.timer = to_ticks(stats["grab_interval"])
    if plant.count >= most:
        game.lose(plant)

# Once it has started, zombies that eat it can't stop it
def grimrose_bitten(game, plant, zombie):
    if plant.count:
        plant.health = max(plant.health, 1)

RULES = {
    "moonflower": {"makes": moonflower_makes},
    "nightshade": {"act": nightshade_act, "look": nightshade_look},
    "shadowshroom": {"eaten": shadow_shroom_eaten},
    "dusklobber": {"act": dusk_lobber_act},
    "grimrose": {"act": grimrose_act, "bitten": grimrose_bitten}
}
