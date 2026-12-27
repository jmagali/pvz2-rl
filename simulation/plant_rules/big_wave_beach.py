"""Special rules of the plants from Big Wave Beach. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# Throws its three bulbs in turn. "count" is the number of the next one. A bulb is back 4 s after it was thrown, which is
# always before its next turn, so there is no need to keep track of that.
def bowling_bulb_act(game, plant):
    stats = game.plant_types[plant.type]
    x = plant.col + 0.5
    if not game.has_target(plant.row, x, game.cols):
        return
    bulb = game.shoot(plant, plant.row, x)[0]
    bulb.damage = stats["bulb_damage"][plant.count - 1]
    bulb.look = plant.count - 1
    plant.count = plant.count % 3 + 1
    plant.timer = to_ticks(stats["attack_interval"])

# Bounces on to the closest zombie further ahead in a lane next to this one
def bowling_bulb_hit(game, projectile, zombie):
    if len(projectile.hit) > game.plant_types[projectile.type]["bounces"]:
        return
    ahead = [
        other for row in game.rows_near(zombie.row, 1) if row != zombie.row
        for other in game.zombies_between(row, zombie.x, game.cols) if other.x > zombie.x and other not in projectile.hit
    ]
    if ahead:
        target = min(ahead, key=lambda other: other.x)
        # It is in the middle of the other lane when it gets there. That takes a moment, even for a zombie that is very close.
        distance = max(target.x - projectile.x, 0.3)
        projectile.y = zombie.row + 0.5
        projectile.rise = (target.row - zombie.row) * projectile.speed / distance
        projectile.targets = 1

# Which bulb it threw just now, or 0
def bowling_bulb_look(game, plant):
    return (plant.count - 2) % 3 + 1 if plant.timer > 0 else 0

# Its shots are the same as those of any other shooter, but in the water it can only bite
def guacodile_act(game, plant):
    x = plant.col + 0.5
    if not game.is_swimming(plant) and game.zombies_between(plant.row, x, game.cols):
        game.shoot(plant, plant.row, x)
        plant.timer = to_ticks(game.plant_types[plant.type]["attack_interval"])

# Rushes down its lane at the first bite, and hurts every zombie it passes. It is out of reach again before it could bite
# the same zombie a second time, so an ordinary projectile that never runs out of targets does all of this.
def guacodile_bitten(game, plant, zombie):
    stats = game.plant_types[plant.type]
    game.lose(plant)
    # From the back of its tile, so that it also hits a zombie that stands on it
    rush = game.shoot(plant, plant.row, plant.col)[0]
    rush.damage, rush.speed = stats["rush_damage"], stats["rush_speed"]
    # More than any level has
    rush.targets = 1000
    rush.look = 1

# On water, and on the sand that the water can reach
def lily_pad_fits(game, row, col):
    return col >= game.cols - game.tide_line and game.is_free(row, col)

def lily_pad_look(game, plant):
    return int(game.grid[plant.row][plant.col] is not None)

# Pulls the zombie under water, however strong it is
def tangle_kelp_stepped_on(game, plant, zombie):
    game.damage(zombie, zombie.health)
    game.show("splash", plant.col, plant.row, 1, 1)
    game.lose(plant)
    return True

# How long the banana is in the air, in seconds
BANANA_TIME = 1

# Lands on the tile that a person picked, over everything that is in the way
def banana_launcher_aimed(game, plant, row, col):
    game.show("falling_shot", col, row, 1, 1, BANANA_TIME).type = plant.type
    game.let_run(land(game, plant, row, col))

def land(game, plant, row, col):
    for _ in range(to_ticks(BANANA_TIME)):
        yield
    stats = game.plant_types[plant.type]
    for zombie in game.zombies_in_area(row, col, *stats["area"]):
        game.damage(zombie, stats["damage"])
    game.damage_obstacles(row, col, *stats["area"], stats["damage"])
    game.show_area("blast", row, col, *stats["area"])

RULES = {
    "bananalauncher": {"aimed": banana_launcher_aimed},
    "bowlingbulb": {"act": bowling_bulb_act, "hit": bowling_bulb_hit, "look": bowling_bulb_look},
    "guacodile": {"act": guacodile_act, "bitten": guacodile_bitten},
    "lilypad": {"fits": lily_pad_fits, "look": lily_pad_look},
    "tanglekelp": {"stepped_on": tangle_kelp_stepped_on}
}
