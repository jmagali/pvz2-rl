"""Special rules of the plants from Pirate Seas. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# Some of its shots are butter instead of corn
def kernel_pult_shot(game, plant, projectile):
    stats = game.plant_types[plant.type]
    if game.rng.random() < stats["butter_chance"]:
        projectile.butter = True
        projectile.damage = stats["butter_damage"]

def kernel_pult_hit(game, projectile, zombie):
    if projectile.butter:
        game.stun(zombie, game.plant_types[projectile.type]["butter_time"], butter=True)

# Throws the zombie back, and then sleeps. Zombies can eat it until it wakes up.
def spring_bean_stepped_on(game, plant, zombie):
    if plant.timer > 0:
        return False
    stats = game.plant_types[plant.type]
    game.push_back(zombie, stats["knockback"])
    plant.timer = to_ticks(stats["sleep_time"])
    return True

RULES = {
    "kernelpult": {"shot": kernel_pult_shot, "hit": kernel_pult_hit},
    "springbean": {"stepped_on": spring_bean_stepped_on}
}
