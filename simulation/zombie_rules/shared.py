"""What several zombies do."""
from simulation.attributes import SPEEDS
from simulation.pieces import to_ticks

# How many seconds something waits, picked at random between the two
def random_ticks(game, fewest, most):
    return to_ticks(game.rng.uniform(fewest, most))

# Counts down its timer, and returns whether that is over
def is_due(zombie):
    zombie.timer = max(zombie.timer - 1, 0)
    return zombie.timer == 0

# Walks to this place and stays there, for zombies that never come closer. Returns whether it is there.
def has_arrived(zombie, x):
    return zombie.x <= x

# The closest plant in front of a zombie, up to this many tiles away. Without "hidden", it skips the ones that zombies walk over.
def plant_ahead(game, zombie, reach, hidden=False):
    for col in range(min(int(zombie.x), game.cols - 1), max(int(zombie.x - reach), 0) - 1, -1):
        plant = game.grid[zombie.row][col]
        if plant is not None and (hidden or game.plant_types[plant.type]["blocks_zombies"]):
            return plant
    return None

# ---- Imps that are thrown ----

# Where imps come down: in the third column
IMP_LANDS = 2.2

# Throws a new zombie from this one to x, in the same row
def throw_new(game, zombie, name, x, seconds=1.2, height=1.3, row=None):
    imp = game.add_zombie(name, zombie.row, zombie.x)
    if imp:
        game.throw(imp, zombie.row if row is None else row, x, seconds, height)
    return imp

# Throws its imps once it has only this part of its health left, one for each number, unless it is so close to the house that
# there is no room. "stage" counts them.
def gargantuar(imp, at=(0.5,)):
    def act(game, zombie, time):
        most = game.zombie_types[zombie.name]["max_health"]
        if zombie.stage < len(at) and zombie.health <= at[zombie.stage] * most and zombie.x >= 3:
            zombie.stage += 1
            throw_new(game, zombie, imp, IMP_LANDS)
        return False
    def look(game, zombie):
        return int(zombie.stage >= len(at))
    return {"act": act, "look": look}

# ---- Zombies that push something ----

# How far apart the things are, in cells
THING_WIDTH = 0.9

# Gives a zombie that just came some things to push
def give_load(game, zombie, name, number=1):
    first = zombie.x
    things = [game.add_zombie(name, zombie.row, first + i * THING_WIDTH, owner=zombie) for i in range(number)]
    zombie.load = [thing for thing in things if thing]
    zombie.x = first + len(zombie.load) * THING_WIDTH

# Pushes its things one step further, which crushes plants with this much damage per second. Returns False once they are gone.
def push(game, zombie, time, damage):
    zombie.load = [thing for thing in zombie.load if thing.health > 0]
    if not zombie.load:
        return False
    zombie.eating = False
    front = zombie.load[0]
    field = game.field_at(front.x)
    if field is not None:
        game.hurt_field(field, damage * time)
        return True
    plant = game.plant_at(zombie.row, front.x)
    if plant is None or roll_over(game, front, plant, damage * time):
        zombie.x -= game.speed_of(zombie) * time
    for i, thing in enumerate(zombie.load):
        thing.row, thing.x = zombie.row, zombie.x - (len(zombie.load) - i) * THING_WIDTH
    return True

# What happens when something heavy rolls over a plant. Returns whether nothing is in its way anymore.
def roll_over(game, zombie, plant, damage):
    rules = game.plant_types[plant.type]
    if rules["spiky"]:
        game.damage(zombie, zombie.health)
        game.hurt_plant(plant, plant.max_health / rules["spiky"])
        return False
    if rules["stepped_on"] and not game.is_frozen(plant) and rules["stepped_on"](game, plant, zombie):
        return True
    return game.hurt_plant(plant, damage)

# Things don't do anything by themselves
def stand_still(game, zombie, time):
    return True

# ---- Fire ----

# Its torch burns every plant it touches, without stopping. Cold puts it out (stage 1), and fire lights it again.
def torch_meets(game, zombie, plant, time):
    if zombie.stage or not game.is_in_the_way(zombie, plant):
        return False
    game.crush(plant)
    game.show("flames", plant.col, plant.row, 1, 1, 0.4)
    return True

def torch_cooled(game, zombie):
    zombie.stage = 1

def torch_hurt(game, zombie, amount, fire):
    if fire:
        zombie.stage = 0
    return amount

def torch_look(game, zombie):
    return zombie.stage

TORCH = {"meets": torch_meets, "cooled": torch_cooled, "hurt": torch_hurt, "look": torch_look}

# ---- Sun ----

# Takes one sun and returns how much it was, or 0. For the AI, that is a sun that was just made. For a person it is one that
# lies on the lawn, which gets a moment to be picked up first.
SUN_IS_SAFE = 2.5
def steal_sun(game, zombie):
    x, y = zombie.x + 0.3, zombie.row + 0.5
    if game.auto_collect:
        if not game.new_suns or game.sun < game.new_suns[0][0]:
            return 0
        amount, sun_x, sun_y = game.new_suns.pop(0)
        game.sun -= amount
    else:
        lying = [sun for sun in game.suns if sun.flying is None and sun.age >= sun.travel + to_ticks(SUN_IS_SAFE)]
        if not lying:
            return 0
        sun = min(lying, key=lambda sun: abs(sun.landing[0] - x) + abs(sun.landing[1] - y))
        game.suns.remove(sun)
        amount, (sun_x, sun_y) = sun.amount, sun.landing
    game.show("stolen_sun", sun_x, sun_y, x - sun_x, y - sun_y, 0.8)
    return amount

# ---- Animals ----

# Lets a group of small animals loose in its own row and the ones next to it, close behind each other
def release_animals(game, zombie, name, number):
    rows = [zombie.row, *(row for row in game.rows_near(zombie.row, 1) if row != zombie.row)]
    for i in range(number):
        game.add_zombie(name, rows[i % len(rows)], min(zombie.x + 0.15 * (i // len(rows)), game.cols))

# ---- Plants that are moved ----

# The closest free tile to the left of a plant where it can stand, or None
def free_tile(game, plant, cols):
    return next((
        col for col in cols if game.is_free(plant.row, col) and game.can_stand(plant.row, col, plant.type)
    ), None)

# Moves a plant to this column of its row, or off the lawn without one
def shove(game, plant, col):
    game.show("shockwave", plant.col, plant.row, 1, 1, 0.3)
    if col is None:
        game.crush(plant)
    else:
        game.move_plant(plant, plant.row, col)
