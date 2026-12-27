"""What plant food does to several plants."""
from simulation.pieces import Obstacle, TICK_SECONDS, to_ticks, ZOMBIE_WIDTH

# How much bigger giant shots are drawn
GIANT = 2.4
# How long something that is thrown at a zombie takes to come down
FALL_SECONDS = 0.8
# More zombies than any level has, for shots that go through all of them
EVERYONE = 1000

def wait(seconds):
    for _ in range(to_ticks(seconds)):
        yield

# Splits something evenly over some seconds, and gives how much of it belongs to each tick, such as 2, 3, 2, 3
def spread(number, seconds):
    ticks, done = to_ticks(seconds), 0
    for i in range(1, ticks + 1):
        yield number * i // ticks - done
        done = number * i // ticks

# All zombies on the lawn that can be hit. Things such as barrels count too.
def everyone(game, grounded=False):
    return [
        zombie for zombies in game.in_row for zombie in zombies
        if zombie.health > 0 and not zombie.charmed and zombie.x <= game.cols and not (grounded and zombie.flying)
    ]

# Some of these, picked at random
def pick(game, options, number):
    return [options[i] for i in game.rng.choice(len(options), min(number, len(options)), replace=False)] if options else []

# The column that the middle of a zombie or grave is in
def column(game, target):
    return min(max(int(target.x + ZOMBIE_WIDTH / 2), 0), game.cols - 1)

# ---- Sun, armor and copies ----

def give_sun(game, plant, food):
    game.make_sun(food["sun"], plant.col + 0.5, plant.row + 0.4)

def give_armor(game, plant, food):
    plant.armor = food["armor"]

# Its copies can explode right away
def armed_copies(game, plant, food):
    for mine in [plant, *game.add_copies(plant, food["copies"])]:
        mine.timer = 0

def copies(game, plant, food):
    game.add_copies(plant, food["copies"])

# ---- Shots ----

# Shoots many of its shots in a short time, whether there is a zombie or not
def barrage(game, plant, shots, seconds, row=None, direction=1, damage=None):
    row = plant.row if row is None else row
    for number in spread(shots, seconds):
        for i in range(number):
            shot = game.shoot(plant, row, plant.col + 0.5, direction, projectiles=1)[0]
            # A little apart, so that they don't look like one
            shot.x -= direction * i * 0.05
            shot.damage = damage or shot.damage
        yield

def giant_shot(game, plant, damage, direction=1):
    shot = game.shoot(plant, plant.row, plant.col + 0.5, direction, projectiles=1)[0]
    shot.damage, shot.size = damage, GIANT
    return shot

# Many peas, and at the end a giant one if it has that
def gatling(game, plant, food, direction=1):
    yield from barrage(game, plant, food["shots"], food["seconds"], direction=direction)
    if "giant_damage" in food:
        yield from wait(food["pause"])
        giant_shot(game, plant, food["giant_damage"], direction)

# ---- Things that come down on zombies ----

# Throws one shot at each of these. They follow their target, so they always hit. "impact" is called for each when they land.
def rain(game, plant, targets, impact):
    if not targets:
        return
    for target in targets:
        game.show("falling_shot", target.x - 0.2, target.row, 1, 1, FALL_SECONDS).type = plant.type
    yield from wait(FALL_SECONDS)
    for target in targets:
        # A grave or ice can be gone by now without damage, for example because of Grave Buster
        if target.health > 0 and (not isinstance(target, Obstacle) or target in game.obstacles):
            impact(target)

# Hurts one zombie, grave or block of ice, and everything around it for less
def hit_with_splash(game, plant, target, damage, splash, hit=None):
    col, fire = column(game, target), game.plant_types[plant.type]["thaws"]
    if target in game.obstacles:
        game.damage_obstacle(target, damage)
    else:
        game.damage(target, damage, fire)
        if hit:
            hit(target)
    if splash:
        for other in game.zombies_in_area(target.row, col, 1, 1, 1):
            if other is not target:
                game.damage(other, splash, fire)
                if hit:
                    hit(other)
        game.damage_obstacles(target.row, col, 1, 1, 1, splash, already_hit=target)
        game.show_area("shockwave", target.row, col, 1, 1, 1, 0.4)

# Several rounds in which every zombie, grave and block of ice gets one
def bombard(game, plant, food, hit=None):
    for _ in range(food.get("volleys", 1)):
        targets = everyone(game) + list(game.obstacles)
        yield from rain(game, plant, targets, lambda target: hit_with_splash(game, plant, target, food["damage"], food.get("splash"), hit))
        yield

# ---- Attacks on an area ----

# Spreads damage over some seconds for everything in an area, given as rows on each side, tiles behind and tiles ahead.
# "each" is called for every zombie in every tick.
def burn(game, plant, damage, seconds, area, each=None, grounded=False):
    ticks = to_ticks(seconds)
    for _ in range(ticks):
        for zombie in game.zombies_in_area(plant.row, plant.col, *area):
            if grounded and zombie.flying:
                continue
            game.damage(zombie, damage / ticks, game.plant_types[plant.type]["thaws"])
            if each:
                each(zombie)
        game.damage_obstacles(plant.row, plant.col, *area, damage / ticks)
        yield

# Spikes in the whole row, which pull zombies to the plant and break everything that rolls over them
def spikes(game, plant, food):
    def drag(zombie):
        if game.zombie_types[zombie.name]["thing"]:
            game.damage(zombie, zombie.health)
        elif not game.resists(zombie, "push"):
            step = food["pull_speed"] * TICK_SECONDS
            zombie.x += max(min(plant.col + 0.2 - zombie.x, step), -step)
    game.show("spikes", 0, plant.row, game.cols, 1, food["seconds"])
    yield from burn(game, plant, food["damage"], food["seconds"], (0, plant.col, game.cols), drag, grounded=True)
