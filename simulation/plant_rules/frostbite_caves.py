"""Special rules of the plants from Frostbite Caves. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# How far apart the three shots of Rotobaga fly, in cells along the row
DIAGONAL_GAP = 0.15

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

# Used up as soon as a zombie is close. The gas covers its own tile and the one ahead.
def stunion_act(game, plant):
    stats = game.plant_types[plant.type]
    if game.zombies_between(plant.row, plant.col, plant.col + 1 + stats["trigger_distance"]):
        for zombie in game.zombies_in_area(plant.row, plant.col, *stats["area"]):
            game.stun(zombie, stats["stun_time"])
        game.show("gas", plant.col, plant.row, 2, 1)
        game.lose(plant)

# Whether a zombie is on the diagonal that goes from this plant to the right (1) or left (-1), and down (1) or up (-1)
def is_on_diagonal(game, plant, right, down):
    row, x = plant.row + down, plant.col + 0.5 + right
    while 0 <= row < game.rows and 0 < x < game.cols:
        if game.in_row[row] and game.zombies_between(row, x - 0.5, x + 0.5):
            return True
        row, x = row + down, x + right
    return False

# Shoots along one diagonal, and returns the shots
def shoot_diagonal(game, plant, right, down, projectiles=None):
    shots = game.shoot(plant, plant.row, plant.col + 0.5, right, projectiles)
    for i, shot in enumerate(shots):
        shot.rise = down * game.plant_types[plant.type]["projectile_speed"]
        # They fly behind each other on the same line, and all start on its own tile
        shot.x = plant.col + 0.5 - right * i * DIAGONAL_GAP
        shot.y = plant.row + 0.5 - down * i * DIAGONAL_GAP
    return shots

# Shoots along each diagonal that has a zombie
def rotobaga_act(game, plant):
    stats = game.plant_types[plant.type]
    for right in (-1, 1):
        for down in (-1, 1):
            if is_on_diagonal(game, plant, right, down):
                shoot_diagonal(game, plant, right, down)
                plant.timer = to_ticks(stats["attack_interval"])

# Only on a plant in ice, one at a time
def hot_potato_fits(game, row, col):
    return (row, col) in game.ice and game.ice[row, col].kind == "ice" and game.tops[row][col] is None

# Melts whatever is left of the ice evenly, so that it is gone right at the end. That also uses up the potato.
def hot_potato_act(game, plant):
    ice = game.ice[plant.row, plant.col]
    ticks_left = plant.born + to_ticks(game.plant_types[plant.type]["melt_time"]) - game.ticks + 1
    game.damage_obstacle(ice, ice.health / max(ticks_left, 1))

RULES = {
    "chardguard": {"act": chard_guard_act, "look": chard_guard_look},
    "stunion": {"act": stunion_act},
    "rotobaga": {"act": rotobaga_act},
    "hotpotato": {"fits": hot_potato_fits, "act": hot_potato_act}
}
