"""Special rules of the plants from Jurassic Marsh. See plant_rules/__init__.py."""
from simulation.plant_rules.shared import explode_when_armed

# Its heavy peas either push the zombie back or stun it
def primal_peashooter_hit(game, projectile, zombie):
    stats = game.plant_types[projectile.type]
    # The giant ones from plant food always push
    if projectile.size > 1 or game.rng.random() < stats["knockback_chance"]:
        game.push_back(zombie, stats["knockback"])
    else:
        game.stun(zombie, stats["stun_time"])

RULES = {
    "primalpeashooter": {"hit": primal_peashooter_hit},
    "primalpotatomine": {"stepped_on": explode_when_armed}
}
