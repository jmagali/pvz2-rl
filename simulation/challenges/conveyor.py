"""A conveyor belt brings the plants, which cost no sun and don't recharge."""
from simulation.challenges.shared import real_level
from simulation.elements.shared import pick
from simulation.pieces import BELT_SIZE, to_ticks

# How many seconds until the next plant comes, and how many there are at the start. The wiki doesn't say, so these are guesses. With
# this interval, planting at random wins about 1 in 10 of these levels.
INTERVAL = 9
AT_START = 2

def make(rng, level, rows, cols, zombie_types):
    level["conveyor"] = real_level(rng, "conveyor", level["world"])
    level["starting_sun"] = level["sky_sun_amount"] = 0

# What can come now, as {plant number: how common it is}. Some plants have a limit, which counts the ones on the lawn too.
def coming(game):
    belt = [part for part in game.level["conveyor"] if part["wave"] <= game.waves_come][-1]
    plants = {}
    for name, (share, most) in belt["plants"].items():
        plant_type = game.plant_names.index(name)
        there = game.belt.count(plant_type) + sum(plant.type == plant_type for plant in game.plants + game.lily_pads)
        if game.allows(plant_type) and (most is None or there < most):
            plants[plant_type] = share
    return plants

def deliver(game):
    plants = coming(game)
    if plants and len(game.belt) < BELT_SIZE:
        game.belt.append(pick(game.rng, plants))

def start(game):
    game.belt = []
    # Everything that this belt can bring
    game.chosen = sorted({game.plant_names.index(name) for part in game.level["conveyor"] for name in part["plants"]})
    game.slots = len(game.chosen)
    for _ in range(AT_START):
        deliver(game)

def tick(game):
    if game.ticks % to_ticks(INTERVAL) == 0:
        deliver(game)

RULES = {
    "title": "Conveyor belt", "share": 30, "excludes": ("last_stand", "locked", "spend_limit", "produce_sun", "max_plants"), "make": make, "start": start, "tick": tick,
    "numbers": lambda game: (len(game.belt) / BELT_SIZE,)
}
