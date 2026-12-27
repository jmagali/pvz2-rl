"""Last Stand: a lot of sun at the start and hardly any after that. The player plants first, and then sends for the zombies."""
from simulation.challenges.shared import real_level
from simulation.pieces import MAX_PLANT_FOOD

# "Sun-producing plants and 0 sun plants are forbidden to be used", apart from Hot Potato in Frostbite Caves
ALLOWED = ("hotpotato",)
MAKE_SUN = "sunbean", "goldleaf"

def make(rng, level, rows, cols, zombie_types):
    sun, food = real_level(rng, "last_stand", level["world"])
    # Some real levels give more than can be kept without the upgrade
    level["last_stand"] = {"food": min(food, MAX_PLANT_FOOD)}
    level["starting_sun"], level["sky_sun_amount"] = sun, 0

def start(game):
    game.plant_food = game.level["last_stand"]["food"]

def allows(game, plant_type):
    name, stats = game.plant_names[plant_type], game.plant_types[plant_type]
    return name in ALLOWED or bool(stats["sun_cost"] and not stats["sun_amount"] and name not in MAKE_SUN)

RULES = {"title": "Last Stand", "share": 20, "excludes": ("conveyor", "locked", "spend_limit", "produce_sun"), "make": make, "start": start, "allows": allows}
