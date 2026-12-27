"""Dinosaurs. In Jurassic Marsh they come from the right with some waves, stay near the right edge of their row and help the zombies.
Nothing can hurt them. They leave when they have done their work, or after a while without any. Perfume-shroom charms the ones
in its row, and then they help us."""
from simulation.elements.shared import pick
from simulation.pieces import DINOSAURS, Dinosaur, TICK_SECONDS, to_ticks

# How many come in a level, and how many different kinds, in how many real levels
NUMBER = 4, 13
KINDS = {1: 10, 2: 9, 3: 11, 4: 6, 5: 3}
# How many of each kind come in all the real levels together
SHARES = {"raptor": 153, "pterodactyl": 70, "t_rex": 60, "stegosaurus": 32, "ankylosaurus": 25}

# Where they stand, as the middle of their body
PLACES = {"raptor": 8.5, "stegosaurus": 7.5, "pterodactyl": 8.0, "t_rex": 8.5, "ankylosaurus": 7.5}
# How fast they come and go, and how fast a raptor runs, in cells per second. Guesses, like most of the times below.
SPEED, RUN_SPEED = 1.5, 2.5
# How many times they do something before they leave. The wiki gives no number for the Ankylosaurus.
USES = {"raptor": 5, "stegosaurus": 3, "pterodactyl": 3, "t_rex": 1, "ankylosaurus": 5}
CHOMPS = 5
# They leave after this many seconds without anything to do
PATIENCE = 30
# How many seconds they need until the next time
REST = {"raptor": 1.5, "stegosaurus": 2, "pterodactyl": 3, "t_rex": 1.5, "ankylosaurus": 2}

KICK = 4                # How many cells a raptor kicks a zombie
KICKED_TO = 2.2         # But not past the third column
SNARED = 3              # How many zombies a Stegosaurus takes at a time
SNARE_TIME = 2          # How long it waits for more of them
FLUNG_TO = 3, 6         # The columns it throws them to
SMASH, SHOCK = 2700, 200    # What it does to the ones on its tail and to the others around it, when it is charmed
CARRY_TIME = 2.5
SECOND_COLUMN = 1.2     # Where a zombie ends up that an Ankylosaurus pushes, when no plant is in its way

def make(rng, level, rows, cols, zombie_types):
    kinds = {}
    for _ in range(pick(rng, KINDS)):
        kind = pick(rng, {name: share for name, share in SHARES.items() if name not in kinds})
        kinds[kind] = SHARES[kind]
    waves = level["waves"][1:]
    # Half of them come in the last third of the level
    later = {i: 1 + i / len(waves) * 2 for i in range(len(waves))}
    level["dinosaurs"] = sorted((
        {"time": waves[pick(rng, later)]["time"], "kind": pick(rng, kinds), "row": int(rng.integers(rows))}
        for _ in range(int(rng.integers(NUMBER[0], NUMBER[1] + 1)))
    ), key=lambda dinosaur: dinosaur["time"])

# The zombies in its row that it can do something with, the ones that are closest to the house first
def victims(game, dinosaur, left, right):
    return sorted((
        zombie for zombie in game.in_row[dinosaur.row]
        if left <= zombie.x <= right and zombie.health > 0 and not zombie.charmed and zombie.flight is None and not zombie.flying
        and not zombie.rising and not game.zombie_types[zombie.name]["thing"]
    ), key=lambda zombie: zombie.x)

# Off the screen
def throw_away(game, zombie):
    game.show("shockwave", zombie.x - 0.2, zombie.row, 1, 1, 0.3)
    game.damage(zombie, zombie.health)
    zombie.health = 0

# ---- What each of them does. They return whether they did something. ----

def raptor(game, dinosaur):
    # Not the ones that it can't kick any further
    near = victims(game, dinosaur, 0 if dinosaur.charmed else KICKED_TO + 1, game.cols)
    if not near:
        dinosaur.goal = PLACES["raptor"]
        return False
    zombie = near[-1]
    # It has to stand behind the zombie
    dinosaur.goal = min(zombie.x + 1, PLACES["raptor"])
    if dinosaur.timer or abs(dinosaur.x - dinosaur.goal) > 0.3:
        return False
    if dinosaur.charmed:
        throw_away(game, zombie)
    else:
        game.throw(zombie, zombie.row, max(zombie.x - KICK, KICKED_TO), 1, over_tall=True)
    return True

# "caught" are the zombies on its tail
def stegosaurus(game, dinosaur):
    dinosaur.caught = [zombie for zombie in dinosaur.caught if zombie in game.zombies and zombie.health > 0 and zombie.row == dinosaur.row]
    for zombie in victims(game, dinosaur, 6.6, 8):
        if not dinosaur.timer and len(dinosaur.caught) < SNARED and zombie not in dinosaur.caught:
            dinosaur.caught.append(zombie)
            dinosaur.waited = 0
    if not dinosaur.caught:
        return False
    dinosaur.waited += 1
    dinosaur.idle = 0
    for zombie in dinosaur.caught:
        zombie.stunned, zombie.eating = max(zombie.stunned, 2), False
    if len(dinosaur.caught) < SNARED and dinosaur.waited < to_ticks(SNARE_TIME):
        return False
    if dinosaur.charmed:
        for zombie in game.zombies_in_area(dinosaur.row, 7, 1, 1, 1):
            game.damage(zombie, SMASH if zombie in dinosaur.caught else SHOCK)
        game.show_area("shockwave", dinosaur.row, 7, 1, 1, 1)
    else:
        for zombie in dinosaur.caught:
            col = int(game.rng.integers(FLUNG_TO[0], FLUNG_TO[1] + 1))
            rows = [row for row in range(game.rows) if game.can_walk(row, col)]
            zombie.stunned = 0
            game.throw(zombie, rows[int(game.rng.integers(len(rows)))], col + 0.2, 1.2, height=1.5, over_tall=True)
    dinosaur.caught = []
    return True

# Not the ones that are too small or too heavy
def pterodactyl(game, dinosaur):
    near = [
        zombie for zombie in victims(game, dinosaur, 0 if dinosaur.charmed else 1, game.cols)
        if "imp" not in zombie.name and not game.zombie_types[zombie.name]["smash"] and not zombie.backward
    ]
    dinosaur.goal = PLACES["pterodactyl"] if not near else near[0].x + 0.3 if dinosaur.charmed else near[-1].x + 0.3
    if not near or dinosaur.timer or abs(dinosaur.x - dinosaur.goal) > 0.3:
        return False
    if dinosaur.charmed:
        throw_away(game, near[0])
    else:
        # From there it eats its way back to the right
        game.throw(near[-1], dinosaur.row, 0.1, CARRY_TIME, height=0.8, over_tall=True)
        near[-1].backward = True
    return True

def t_rex(game, dinosaur):
    if dinosaur.timer:
        return False
    if dinosaur.charmed:
        near = victims(game, dinosaur, 7.4, 8.8)
        if near:
            throw_away(game, near[0])
        return bool(near)
    near = victims(game, dinosaur, 0, 8.8)
    for zombie in near:
        zombie.hurried, zombie.backward = True, False
    if near:
        game.show("roar", 0, dinosaur.row, game.cols, 1, 1)
    return bool(near)

# Pushes the plant in this tile and all the ones that touch it from the left one tile further, like a Mecha-Football Zombie
def push_plants(game, row, col):
    line = []
    while col >= 0 and game.grid[row][col] is not None:
        line.append(game.grid[row][col])
        col -= 1
    for plant in reversed(line):
        to = plant.col - 1
        game.show("shockwave", plant.col, row, 1, 1, 0.3)
        if to >= 0 and game.is_free(row, to) and game.can_stand(row, to, plant.type):
            game.move_plant(plant, row, to)
        elif to < 0:
            game.crush(plant)

def ankylosaurus(game, dinosaur):
    if dinosaur.timer:
        return False
    near = victims(game, dinosaur, 6.6, 8.2)
    if dinosaur.charmed:
        for zombie in near:
            throw_away(game, zombie)
        return bool(near)
    if not near:
        # It also makes room for the zombies that will come
        plant = next((plant for plant in game.grid[dinosaur.row][:6:-1] if plant is not None), None)
        if plant is not None:
            push_plants(game, dinosaur.row, plant.col)
            dinosaur.timer = to_ticks(REST["ankylosaurus"])
        return False
    zombie = near[0]
    plant = next((plant for plant in game.grid[dinosaur.row][int(zombie.x)::-1] if plant is not None), None)
    game.throw(zombie, dinosaur.row, min(plant.col + 1.0 if plant else SECOND_COLUMN, zombie.x), 0.6, height=0, over_tall=True)
    # A frozen zombie doesn't push anything
    if plant is not None and not zombie.frozen:
        push_plants(game, dinosaur.row, plant.col)
    return True

ACTS = {"raptor": raptor, "stegosaurus": stegosaurus, "pterodactyl": pterodactyl, "t_rex": t_rex, "ankylosaurus": ankylosaurus}

def start(game):
    game.coming_dinosaurs = list(game.level["dinosaurs"])

def tick(game):
    while game.coming_dinosaurs and game.ticks >= to_ticks(game.coming_dinosaurs[0]["time"]):
        new = game.coming_dinosaurs.pop(0)
        game.dinosaurs.append(Dinosaur(new["kind"], new["row"], game.cols + 1.0, PLACES[new["kind"]], USES[new["kind"]]))
    for dinosaur in game.dinosaurs:
        dinosaur.came_from = dinosaur.x
        dinosaur.timer = max(dinosaur.timer - 1, 0)
        dinosaur.idle += 1
        if not dinosaur.leaving:
            if dinosaur.x <= game.cols - 0.3 and ACTS[dinosaur.kind](game, dinosaur):
                dinosaur.uses -= 1
                dinosaur.idle = 0
                dinosaur.timer = to_ticks(REST[dinosaur.kind])
            # It finishes what it is doing before it goes
            dinosaur.leaving = not dinosaur.uses or dinosaur.idle >= to_ticks(PATIENCE)
        goal = game.cols + 1.5 if dinosaur.leaving else dinosaur.goal
        if not (dinosaur.leaving and dinosaur.timer):
            here = dinosaur.x <= game.cols - 0.3 and not dinosaur.leaving
            step = (RUN_SPEED if here else SPEED) * TICK_SECONDS
            dinosaur.x += min(max(goal - dinosaur.x, -step), step)
    game.dinosaurs = [dinosaur for dinosaur in game.dinosaurs if not dinosaur.leaving or dinosaur.x < game.cols + 1.4]

# From now on it is on our side. Returns whether it wasn't already.
def charm(dinosaur):
    if dinosaur.charmed or dinosaur.leaving:
        return False
    dinosaur.charmed = True
    if dinosaur.kind == "t_rex":
        dinosaur.uses = CHOMPS
    return True

RULES = {"make": make, "start": start, "tick": tick}
