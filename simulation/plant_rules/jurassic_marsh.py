"""Special rules of the plants from Jurassic Marsh. See plant_rules/__init__.py."""
from simulation.elements.dinosaurs import charm
from simulation.plant_rules.shared import explode_when_armed

# Its heavy peas either push the zombie back or stun it
def primal_peashooter_hit(game, projectile, zombie):
    stats = game.plant_types[projectile.type]
    # The giant ones from plant food always push
    if projectile.size > 1 or game.rng.random() < stats["knockback_chance"]:
        game.push_back(zombie, stats["knockback"])
    else:
        game.stun(zombie, stats["stun_time"])

# It is used up at once, and only of use in a row with a dinosaur that isn't charmed yet
def perfume_shroom_fits(game, row, col):
    return game.is_free(row, col) and any(
        dinosaur.row == row and not dinosaur.charmed and not dinosaur.leaving for dinosaur in game.dinosaurs
    )

def perfume_shroom_placed(game, plant, before):
    for dinosaur in game.dinosaurs:
        if dinosaur.row == plant.row:
            charm(dinosaur)
    game.show("fumes", 0, plant.row, game.cols, 1, 1)
    game.lose(plant)

RULES = {
    "perfumeshroom": {"fits": perfume_shroom_fits, "placed": perfume_shroom_placed},
    "primalpeashooter": {"hit": primal_peashooter_hit},
    "primalpotatomine": {"stepped_on": explode_when_armed}
}
