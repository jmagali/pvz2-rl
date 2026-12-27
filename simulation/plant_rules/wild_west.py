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

# The first zombie that bites it dies, and its gas stuns the ones around it
def chili_bean_bitten(game, plant, zombie):
    stats = game.plant_types[plant.type]
    game.damage(zombie, zombie.health)
    for other in game.zombies_in_area(plant.row, plant.col, *stats["area"]):
        game.stun(other, stats["stun_time"])
    game.show_area("gas", plant.row, plant.col, *stats["area"])
    game.lose(plant)

# How far apart its heads are, in rows. The same as in its drawing.
HEAD_GAP = 0.15

# It can also go on a Pea Pod that still has room for a head
def pea_pod_fits(game, row, col):
    plant = game.grid[row][col]
    if plant is None:
        return game.is_free(row, col)
    stats = game.plant_types[plant.type]
    return stats["act"] is pea_pod_act and plant.count < stats["max_count"]

# The new one takes the place of the old one, so it is back to full health
def pea_pod_placed(game, plant, before):
    if before is not None:
        plant.count = before.count + 1
        plant.timer = before.timer

# One pea from every head at the same time
def pea_pod_act(game, plant):
    x = plant.col + 0.5
    if any(zombie.x + ZOMBIE_WIDTH >= x for zombie in game.in_row[plant.row]):
        for i in range(plant.count):
            pea = game.shoot(plant, plant.row, x)[0]
            pea.y += 0.09 + (i - (plant.count - 1) / 2) * HEAD_GAP
        plant.timer = to_ticks(game.plant_types[plant.type]["attack_interval"])

def pea_pod_look(game, plant):
    return plant.count - 1

RULES = {
    "splitpea": {"act": split_pea_act},
    "chilibean": {"bitten": chili_bean_bitten},
    "peapod": {"fits": pea_pod_fits, "placed": pea_pod_placed, "act": pea_pod_act, "look": pea_pod_look}
}
