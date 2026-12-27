"""Special rules of the plants from Neon Mixtape Tour. See plant_rules/__init__.py."""
from simulation.pieces import ZOMBIE_WIDTH, to_ticks

# Every fifth beat is a strong one. "count" is the beat that comes next, from 1 to 5.
def phat_beet_act(game, plant):
    stats = game.plant_types[plant.type]
    targets = game.zombies_in_area(plant.row, plant.col, *stats["area"])
    if not targets:
        return
    strong = plant.count == stats["max_count"]
    for zombie in targets:
        game.damage(zombie, stats["strong_damage" if strong else "damage"])
    plant.count = 1 if strong else plant.count + 1
    plant.timer = to_ticks(stats["attack_interval"])
    game.show_area("shockwave", plant.row, plant.col, *stats["area"], seconds=0.6 if strong else 0.3)

# It hides until a zombie has walked over it, and then hits it from behind. It only reaches zombies whose whole body is past
# its middle, up to one tile further, and never the ones still in front of it. "count" is how many more half seconds it
# stays up without a target, so 0 means that it is hidden.
def celery_stalker_act(game, plant):
    stats = game.plant_types[plant.type]
    passed = [
        zombie for zombie in game.zombies_between(plant.row, plant.col - 1, plant.col + 0.5)
        if plant.col - 1 <= zombie.x <= plant.col + 0.5 - ZOMBIE_WIDTH and not zombie.flying
    ]
    for zombie in passed:
        game.damage(zombie, stats["damage"])
    if passed:
        plant.count = stats["max_count"]
    elif plant.count:
        plant.count -= 1
    else:
        return
    plant.timer = to_ticks(stats["attack_interval"])

# Zombies can only eat it from the right, while it is up
def celery_stalker_blocks(game, plant, zombie):
    return plant.count > 0 and zombie.x > plant.col + 0.5

def celery_stalker_look(game, plant):
    return int(plant.count == 0)

# Sends every zombie back to where it came from, healed. A cone or bucket that was knocked off doesn't come back, and as long
# as a zombie has some of it left, its body isn't hurt yet.
def thyme_warp_placed(game, plant, before):
    body = game.plant_types[plant.type]["body_health"]
    for zombie in game.zombies:
        if game.zombie_types[zombie.name]["thing"] or zombie.flight:
            continue
        game.push_back(zombie, game.cols)
        zombie.health = max(zombie.health, min(body, game.zombie_types[zombie.name]["max_health"]))
    game.show("shockwave", 0, 0, game.cols, game.rows)
    game.lose(plant)

# One bite is enough to send a zombie to a lane next to this one
def garlic_bitten(game, plant, zombie):
    game.stun(zombie, game.plant_types[plant.type]["stun_time"])
    lanes = [row for row in game.rows_near(plant.row, 1) if row != plant.row]
    game.move_row(zombie, lanes[int(game.rng.integers(len(lanes)))])

# A new one grows where its spore killed a zombie
def spore_shroom_hit(game, projectile, zombie):
    col = min(max(int(zombie.x + ZOMBIE_WIDTH / 2), 0), game.cols - 1)
    if zombie.health <= 0 and game.fits(zombie.row, col, projectile.type):
        game.put(zombie.row, col, projectile.type)

# Only goes where a plant was eaten that could stand there again. It counts as a plant that swims, because it changes into
# the other plant at once, and only that one has to suit the water.
def intensive_carrot_fits(game, row, col):
    fallen = game.ground.get(("fallen", row, col))
    return fallen is not None and game.fits(row, col, fallen.type)

# Changes into a new plant of the kind that was eaten
def intensive_carrot_placed(game, plant, before):
    fallen = game.ground["fallen", plant.row, plant.col]
    revived = game.put(plant.row, plant.col, fallen.type)
    placed = game.plant_types[revived.type]["placed"]
    if placed:
        placed(game, revived, None)
    revived.health = revived.max_health * game.plant_types[plant.type]["revived_health"]

RULES = {
    "phatbeet": {"act": phat_beet_act},
    "celerystalker": {"act": celery_stalker_act, "blocks": celery_stalker_blocks, "look": celery_stalker_look},
    "thymewarp": {"placed": thyme_warp_placed},
    "garlic": {"bitten": garlic_bitten},
    "sporeshroom": {"hit": spore_shroom_hit},
    "intensivecarrot": {"fits": intensive_carrot_fits, "placed": intensive_carrot_placed}
}
