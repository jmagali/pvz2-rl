"""Special rules of the plants from Wild West. See plant_rules/__init__.py."""
import math
from simulation.pieces import ZOMBIE_WIDTH, to_ticks

# Each of its heads only shoots when a zombie, grave or ice is on that side
def split_pea_act(game, plant):
    zombies = game.in_row[plant.row]
    if not zombies and not game.obstacles:
        return
    stats = game.plant_types[plant.type]
    x = plant.col + 0.5
    ahead = any(zombie.x + ZOMBIE_WIDTH >= x for zombie in zombies) or game.obstacles_between(plant.row, x, game.cols)
    behind = any(zombie.x <= x for zombie in zombies) or game.obstacles_between(plant.row, 0, x)
    if not ahead and not behind:
        return
    if ahead:
        game.shoot(plant, plant.row, x)
    if behind:
        game.shoot(plant, plant.row, x, direction=-1, projectiles=stats["projectiles_back"])
    plant.timer = to_ticks(stats["attack_interval"])

# The first zombie that bites it dies, and its gas stuns the ones around it
def chili_bean_bitten(game, plant, zombie):
    if game.resists(zombie, "bean"):
        return
    stats = game.plant_types[plant.type]
    game.damage(zombie, zombie.health)
    for other in game.zombies_in_area(plant.row, plant.col, *stats["area"]):
        game.stun(other, stats["stun_time"])
    game.show_area("gas", plant.row, plant.col, *stats["area"])
    game.lose(plant)

# How far apart its heads are, in rows. The same as in its drawing.
HEAD_GAP = 0.15

# It can also go on a Pea Pod that still has room for a head and isn't frozen
def pea_pod_fits(game, row, col):
    plant = game.grid[row][col]
    if plant is None:
        return game.is_free(row, col)
    stats = game.plant_types[plant.type]
    return stats["act"] is pea_pod_act and plant.count < stats["max_count"] and not game.is_frozen(plant)

# The new one takes the place of the old one, so it is back to full health. Frost on it stays.
def pea_pod_placed(game, plant, before):
    if before is not None:
        plant.count = before.count + 1
        plant.timer = before.timer
        plant.frost = before.frost

# One pea from every head at the same time
def pea_pod_act(game, plant):
    x = plant.col + 0.5
    if any(zombie.x + ZOMBIE_WIDTH >= x for zombie in game.in_row[plant.row]) or game.obstacles_between(plant.row, x, game.cols):
        for i in range(plant.count):
            pea = game.shoot(plant, plant.row, x)[0]
            pea.y += 0.09 + (i - (plant.count - 1) / 2) * HEAD_GAP
        plant.timer = to_ticks(game.plant_types[plant.type]["attack_interval"])

def pea_pod_look(game, plant):
    return plant.count - 1

# How long a flash of lightning is shown, in seconds
FLASH_SECONDS = 0.3

# Hits the closest zombie in front of it, and then jumps on to the next one close by
def lightning_reed_act(game, plant):
    stats = game.plant_types[plant.type]
    x, row = plant.col + 0.5, plant.row
    near = [
        zombie for lane in game.rows_near(row, stats["rows_each_side"]) for zombie in game.zombies_between(lane, x, game.cols)
    ]
    hurt = game.damage
    if not near:
        # Without zombies it hits a grave or ice
        hurt = game.damage_obstacle
        near = [block for lane in game.rows_near(row, stats["rows_each_side"]) for block in game.obstacles_between(lane, x, game.cols)]
    if not near:
        return
    plant.timer = to_ticks(stats["attack_interval"])

    def distance(zombie):
        return math.hypot(zombie.x + ZOMBIE_WIDTH / 2 - x, zombie.row - row)
    # The flash starts at the top of the plant
    height = row + 0.25
    hit = []
    while near:
        target = min(near, key=distance)
        hurt(target, stats["damage"])
        hurt = game.damage
        hit.append(target)
        middle = target.x + ZOMBIE_WIDTH / 2
        game.show("lightning", x, height, middle - x, target.row + 0.45 - height, FLASH_SECONDS)
        if len(hit) == stats["max_targets"]:
            break
        x, row, height = middle, target.row, target.row + 0.45
        reach = stats["arc_reach"]
        near = [
            zombie for lane in game.rows_near(row, reach) for zombie in game.in_row[lane]
            if zombie.health > 0 and zombie not in hit and distance(zombie) <= reach
        ]

# Also for the zombies that only get its splash
def winter_melon_hit(game, projectile, zombie):
    game.chill(zombie, game.plant_types[projectile.type]["chill_time"])

RULES = {
    "splitpea": {"act": split_pea_act},
    "chilibean": {"bitten": chili_bean_bitten},
    "peapod": {"fits": pea_pod_fits, "placed": pea_pod_placed, "act": pea_pod_act, "look": pea_pod_look},
    "lightningreed": {"act": lightning_reed_act},
    "wintermelon": {"hit": winter_melon_hit}
}
