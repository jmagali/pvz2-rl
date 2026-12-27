"""Special rules of the plants that are bought with gems. See plant_rules/__init__.py."""
import math
from simulation.pieces import TICK_SECONDS, ZOMBIE_WIDTH, to_ticks

# Jumps on a zombie on its own tile or the ones right behind and in front of it. The one furthest behind goes first.
def squash_act(game, plant):
    near = [
        zombie.x for zombie in game.zombies_between(plant.row, plant.col - 1, plant.col + 2) if -1 <= zombie.x - plant.col < 2
    ]
    if near:
        col = min(math.floor(min(near)), game.cols - 1)
        for zombie in game.zombies_in_area(plant.row, col, 0, 0, 0):
            game.damage(zombie, game.plant_types[plant.type]["damage"])
        game.show_area("shockwave", plant.row, col, 0, 0, 0)
        game.lose(plant)

# The zombie that ate it changes sides. Its body is healthy again, but armour that it lost stays gone.
def hypno_shroom_eaten(game, plant, zombie):
    # With plant food, it also becomes the Gargantuar of its world
    giant = next((name for name, stats in game.zombie_types.items() if stats["world"] == game.world and stats["smash"] and "gargantuar" in name), None)
    if plant.boosted and giant and not game.resists(zombie, "charm"):
        game.turn_into(zombie, giant)
        zombie.stage = 9    # It has no imp to throw anymore
        game.charm(zombie)
        return
    zombie.health = max(zombie.health, game.zombie_types["basic"]["max_health"])
    game.charm(zombie)

# Whether it lost so much health that it shoots half as often
def pea_nut_look(game, plant):
    return int(plant.max_health - plant.health >= game.plant_types[plant.type]["cracks_after"])

def pea_nut_act(game, plant):
    if game.has_target(plant.row, plant.col + 0.5, game.cols):
        game.shoot(plant, plant.row, plant.col + 0.5)
        interval = game.plant_types[plant.type]["attack_interval"]
        plant.timer = to_ticks(interval * 2 if pea_nut_look(game, plant) else interval)

def closest_to_house(game):
    zombies = (zombie for zombie in game.zombies if zombie.health > 0 and not zombie.charmed)
    return min(zombies, key=lambda zombie: zombie.x, default=None)

def homing_thistle_act(game, plant):
    target = closest_to_house(game)
    if target is not None:
        stats = game.plant_types[plant.type]
        for projectile in game.shoot(plant, plant.row, plant.col + 0.5):
            projectile.target = target
            projectile.expires = game.ticks + to_ticks(stats["homing_time"])
        plant.timer = to_ticks(stats["attack_interval"])

# Flies straight at its target, over everything else, and looks for another one if something else got it first
def homing_thistle_fly(game, projectile):
    target = projectile.target
    if target.health <= 0 or target.charmed or target not in game.zombies:
        target = projectile.target = closest_to_house(game)
    if target is None or game.ticks >= projectile.expires:
        return False
    
    speed = game.plant_types[projectile.type]["projectile_speed"]
    x, y = target.x + ZOMBIE_WIDTH / 2 - projectile.x, target.row + 0.5 - projectile.y
    distance = math.hypot(x, y)
    if distance <= speed * TICK_SECONDS + ZOMBIE_WIDTH / 2:
        game.strike(projectile, target)
        return False
    projectile.speed, projectile.rise = speed * x / distance, speed * y / distance
    projectile.x += projectile.speed * TICK_SECONDS
    projectile.y += projectile.rise * TICK_SECONDS
    projectile.row = math.floor(projectile.y)
    return True

# From the first zombie it hurts on, it loses one of its charges every half second, and explodes when they are gone
def ghost_pepper_act(game, plant):
    stats = game.plant_types[plant.type]
    if plant.count == 0:
        for zombie in game.zombies_in_area(plant.row, plant.col, *stats["explosion_area"]):
            game.damage(zombie, stats["explosion_damage"])
        game.show_area("blast", plant.row, plant.col, *stats["explosion_area"])
        game.lose(plant)
        return
    
    targets = game.zombies_in_area(plant.row, plant.col, *stats["area"])
    for zombie in targets:
        game.damage(zombie, stats["damage"])
    if targets or ghost_pepper_look(game, plant):
        plant.count -= 1
        plant.timer = to_ticks(stats["attack_interval"])

# Whether it has started haunting
def ghost_pepper_look(game, plant):
    return int(plant.count < game.plant_types[plant.type]["count"])

# Pulls zombies next to the tile in front of it onto that tile. Another Sweet Potato keeps the ones that are at its own.
def sweet_potato_act(game, plant):
    front = plant.col + 1
    for row in game.rows_near(plant.row, 1):
        beside = game.grid[row][plant.col]
        if beside is not None and beside.type == plant.type and not game.is_frozen(beside):
            continue
        for zombie in game.zombies_between(row, front, front + 1):
            if front <= zombie.x < front + 1:
                game.move_row(zombie, plant.row)

# Its shot does no damage, but leaves a puddle under the zombie
def sap_fling_hit(game, projectile, zombie):
    col = min(max(int(zombie.x), 0), game.cols - 1)
    game.cover("sap", zombie.row, col, projectile.type, game.plant_types[projectile.type]["sap_time"])

# One tick more than needed, so that zombies are still slowed when the window draws them and the AI looks
def sap_fling_lies(game, patch):
    for zombie in game.zombies_between(patch.row, patch.col, patch.col + 1):
        game.slow(zombie, 2 * TICK_SECONDS)

# Its storm blows away the whole lane as soon as it is planted. The chill only starts to wear off after that.
def hurrikale_placed(game, plant, before):
    stats = game.plant_types[plant.type]
    for zombie in game.zombies_between(plant.row, -1, game.cols):
        game.blow_back(zombie, stats["knockback"], stats["blow_time"])
        game.chill(zombie, stats["chill_time"])
    game.show("wind", 0, plant.row, game.cols, 1, stats["blow_time"])
    game.lose(plant)

# Bursts under the first zombie that steps on it, and leaves lava on its tile
def lava_guava_stepped_on(game, plant, zombie):
    game.explode(plant)
    game.cover("lava", plant.row, plant.col, plant.type, game.plant_types[plant.type]["lava_time"], blocks=True)
    return True

def lava_guava_lies(game, patch):
    stats = game.plant_types[patch.type]
    for zombie in game.zombies_between(patch.row, patch.col, patch.col + 1):
        # The burning ground from plant food can't reach what flies
        if patch.kind != "fissure":
            game.damage(zombie, stats["lava_damage"] * TICK_SECONDS)
        elif not zombie.flying and int(zombie.x) == patch.col:
            game.damage(zombie, stats["plant_food"]["damage_per_second"] * TICK_SECONDS)

# Shrinks zombies for good, except the ones that can't move right now
def shrink(game, plant, zombies):
    stats = game.plant_types[plant.type]
    for other in zombies:
        if not other.frozen and not other.stunned and not game.resists(other, "shrink"):
            other.weakness = stats["shrunk_weakness"]
            other.bite = stats["shrunk_bite"]
            game.stun(other, stats["shrink_time"])

# Goes for the zombies around it
def shrinking_violet_stepped_on(game, plant, zombie):
    stats = game.plant_types[plant.type]
    shrink(game, plant, game.zombies_in_area(plant.row, plant.col, *stats["area"]))
    game.show_area("shockwave", plant.row, plant.col, *stats["area"])
    game.lose(plant)
    return True

def electric_currant_act(game, plant):
    stats = game.plant_types[plant.type]
    if game.ticks >= plant.ready_at:
        targets = game.zombies_in_area(plant.row, plant.col, *stats["area"])
        for zombie in targets:
            game.damage(zombie, stats["plant_food"]["damage"] if plant.boosted else stats["damage"])
            game.push_back(zombie, stats["knockback"])
        if targets:
            plant.ready_at = game.ticks + to_ticks(stats["attack_interval"])
            game.show("lightning", plant.col, plant.row + 0.2, 1, 0.6, 0.3)
    # All fences follow the game clock, so their lightning never stops
    if game.ticks % to_ticks(stats["fence_interval"]) == 0:
        electric_fences(game, plant, stats)

# The fences to the next Electric Currant to its right and to the next one below it. Together that covers all pairs.
# One in ice doesn't count, so the fence goes on to the next.
def electric_fences(game, plant, stats):
    def reach(other, zombies):
        # A fence with plant food on one of its ends is stronger
        damage = stats["plant_food"]["damage"] if plant.boosted or other.boosted else stats["fence_damage"]
        for zombie in zombies:
            game.damage(zombie, damage)
    for col in range(plant.col + 1, game.cols):
        other = game.grid[plant.row][col]
        if other is not None and other.type == plant.type and not game.is_frozen(other):
            if col > plant.col + 1:
                reach(other, game.zombies_between(plant.row, plant.col + 1, col))
            game.show("lightning", plant.col + 0.5, plant.row + 0.5, col - plant.col, 0, stats["fence_interval"])
            break
    for row in range(plant.row + 1, game.rows):
        other = game.grid[row][plant.col]
        if other is not None and other.type == plant.type and not game.is_frozen(other):
            for between in range(plant.row + 1, row):
                reach(other, game.zombies_between(between, plant.col, plant.col + 1))
            game.show("lightning", plant.col + 0.5, plant.row + 0.5, 0, row - plant.row, stats["fence_interval"])
            break

# Its count is the stage it is in, from 1 to 3
def kiwibeast_act(game, plant):
    stats = game.plant_types[plant.type]
    stage = stats["stages"][plant.count - 1]
    targets = game.zombies_in_area(plant.row, plant.col, *stage["area"])
    if targets:
        for zombie in targets:
            game.damage(zombie, stage["damage"])
        game.show_area("shockwave", plant.row, plant.col, *stage["area"])
        plant.timer = to_ticks(stats["attack_interval"])

# Throws back the zombies that are eating it
def kiwibeast_push(game, plant):
    for other in game.zombies_between(plant.row, plant.col, plant.col + 1):
        if other.eating:
            game.push_back(other, game.plant_types[plant.type]["knockback"])

# Grows once it has lost enough health, which throws back the zombies that are eating it
def kiwibeast_bitten(game, plant, zombie):
    stats = game.plant_types[plant.type]
    lost = plant.max_health - plant.health
    if plant.count < len(stats["stages"]) and lost >= stats["stages"][plant.count]["health_lost"]:
        plant.count += 1
        kiwibeast_push(game, plant)

def kiwibeast_look(game, plant):
    return plant.count - 1

RULES = {
    "squash": {"act": squash_act},
    "hypnoshroom": {"eaten": hypno_shroom_eaten},
    "peanut": {"act": pea_nut_act, "look": pea_nut_look},
    "homingthistle": {"act": homing_thistle_act, "fly": homing_thistle_fly},
    "ghostpepper": {"act": ghost_pepper_act, "look": ghost_pepper_look},
    "sweetpotato": {"act": sweet_potato_act},
    "sapfling": {"hit": sap_fling_hit, "lies": sap_fling_lies},
    "hurrikale": {"placed": hurrikale_placed},
    "lavaguava": {"stepped_on": lava_guava_stepped_on, "lies": lava_guava_lies},
    "shrinkingviolet": {"stepped_on": shrinking_violet_stepped_on},
    "electriccurrant": {"act": electric_currant_act},
    "kiwibeast": {"act": kiwibeast_act, "bitten": kiwibeast_bitten, "look": kiwibeast_look}
}
