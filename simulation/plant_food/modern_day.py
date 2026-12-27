"""What plant food does to the plants from Modern Day. See plant_food/__init__.py."""
from simulation.plant_food.shared import everyone, giant_shot, hit_with_splash, pick, rain, wait

# As much sun as it would make now, which depends on the plants around it
def sun_and_shield(game, plant, food):
    game.make_sun(game.sun_from(plant), plant.col + 0.5, plant.row + 0.4)
    plant.armor = food["armor"]

# All its leaves are back, and its attacks stay stronger from now on. See nightshade_act in plant_rules.
def large_leaves(game, plant, food):
    plant.count, plant.boosted = game.plant_types[plant.type]["max_count"], True
    for _ in range(food["shots"]):
        giant_shot(game, plant, food["damage"])
        yield from wait(food["seconds"] / food["shots"])

# For zombies that are poisoned already, all of the damage comes at once instead
def poison_all(game, plant, food):
    yield from wait(food["seconds"])
    stats = game.plant_types[plant.type]
    for zombie in everyone(game):
        if zombie.poisoned:
            zombie.poisoned = 0
            game.damage(zombie, food["damage"])
        else:
            game.poison(zombie, stats["poison_time"], stats["poison_damage"])
    game.show("gas", 0, 0, game.cols, game.rows)

def big_buds(game, plant, food):
    targets = pick(game, everyone(game) or list(game.obstacles), food["shots"])
    return rain(game, plant, targets, lambda target: hit_with_splash(game, plant, target, food["damage"], food["splash"]))

# Takes the strongest zombie on the lawn, wherever it is. The strongest kinds only get hurt.
def grab_strongest(game, plant, food):
    options = [zombie for zombie in everyone(game, grounded=True) if not game.zombie_types[zombie.name]["thing"]]
    if options:
        target = max(options, key=lambda zombie: (zombie.health, -zombie.x))
        heavy = game.zombie_types[target.name]["smash"] or target.name in food["only_hurts"]
        game.show("shockwave", target.x - 0.2, target.row, 1, 1)
        game.damage(target, food["damage"] if heavy else target.health)

RULES = {
    "moonflower": sun_and_shield,
    "nightshade": large_leaves,
    "shadowshroom": poison_all,
    "dusklobber": big_buds,
    "grimrose": grab_strongest
}
