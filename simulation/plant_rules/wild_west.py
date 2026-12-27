"""Special rules of the plants from Wild West. See plant_rules/__init__.py."""
from simulation.pieces import ZOMBIE_WIDTH, to_ticks

# Each of its heads only shoots when a zombie is on that side
def split_pea_act(game, plant):
    zombies = game.in_row[plant.row]
    if not zombies:
        return
    stats = game.plant_types[plant.type]
    x = plant.col + 0.5
    ahead = any(zombie.x + ZOMBIE_WIDTH >= x for zombie in zombies)
    behind = any(zombie.x <= x for zombie in zombies)
    if ahead:
        game.shoot(plant, plant.row, x)
    if behind:
        game.shoot(plant, plant.row, x, direction=-1, projectiles=stats["projectiles_back"])
    plant.timer = to_ticks(stats["attack_interval"])

RULES = {
    "splitpea": {"act": split_pea_act}
}
