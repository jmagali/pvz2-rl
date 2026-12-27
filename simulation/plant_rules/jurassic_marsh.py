"""Special rules of the plants from Jurassic Marsh. See plant_rules/__init__.py."""
from simulation.plant_rules.shared import explode_when_armed

# Its heavy peas either push the zombie back or stun it
def primal_peashooter_hit(game, projectile, zombie):
    stats = game.plant_types[projectile.type]
    if game.rng.random() < stats["knockback_chance"]:
        game.push_back(zombie, stats["knockback"])
    else:
        game.stun(zombie, stats["stun_time"])

# Its scent calls a dinosaur, which runs along the row from the left and kicks the first few zombies off the lawn
def perfume_shroom_placed(game, plant, before):
    for runner in game.shoot(plant, plant.row, 0.0):
        runner.targets = int(game.rng.integers(1, game.plant_types[plant.type]["max_kicks"] + 1))
    game.show_area("gas", plant.row, plant.col, 0, 0, 0)
    game.lose(plant)

def perfume_shroom_hit(game, projectile, zombie):
    game.damage(zombie, zombie.health)

RULES = {
    "primalpeashooter": {"hit": primal_peashooter_hit},
    "perfumeshroom": {"placed": perfume_shroom_placed, "hit": perfume_shroom_hit},
    "primalpotatomine": {"stepped_on": explode_when_armed}
}
