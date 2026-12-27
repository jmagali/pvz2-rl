"""Special rules of the plants from Frostbite Caves. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# Throws back all zombies right in front of it. That costs one of its leaves, and without leaves it is only a wall.
def chard_guard_act(game, plant):
    if plant.count == 0:
        return
    stats = game.plant_types[plant.type]
    near = game.zombies_between(plant.row, plant.col + 0.5, plant.col + 2)
    if near:
        for zombie in near:
            game.push_back(zombie, stats["knockback"])
        plant.count -= 1
        plant.timer = to_ticks(stats["attack_interval"])

# How many leaves it has used
def chard_guard_look(game, plant):
    return game.plant_types[plant.type]["max_count"] - plant.count

RULES = {
    "chardguard": {"act": chard_guard_act, "look": chard_guard_look}
}
