# The plants of group A: the ones from Player's House, Wild West and Far Future
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.pieces import Zombie
from simulation.environment import training_environemnt
from display import renderer
from display.window import Window

def ok(name, good):
    print("ok  " if good else "FAIL", name)

# An endless level without zombies of its own. The first plant is only chosen to be able to start.
def new(*zombies):
    game = Game(5, 9, np.random.default_rng(0))
    game.choose(0)
    game.start()
    game.chosen = list(range(len(game.plant_names)))
    game.spawns, game.next_spawn = [{"time": 99999, "zombie": "basic"}], 0
    game.zombies = list(zombies)
    return game

def put(game, row, col, name):
    plant_type = game.plant_names.index(name)
    game.sun, game.recharge = 9999, [0] * len(game.plant_names)
    assert game.place(row, col, plant_type), name
    return game.grid[row][col]

def run(game, seconds):
    for _ in range(round(seconds * 10)):
        game.tick()

HEALTH = 1290

def walking(row, x):
    return Zombie("buckethead", row, x, HEALTH)

# Stays where it is
def still(row, x):
    zombie = walking(row, x)
    zombie.stunned = 99999
    return zombie

def lost(zombie):
    return HEALTH - zombie.health

def close(a, b):
    return abs(a - b) < 1e-6

# When a zombie lost health and how much, as [(seconds, damage)]
def hit_times(game, zombie, seconds, stop=False):
    hits = []
    for i in range(round(seconds * 10)):
        before = zombie.health
        game.tick()
        if zombie.health < before:
            hits.append(((i + 1) / 10, before - zombie.health))
            if stop:
                break
    return hits

# The seconds from each hit to the next
def gaps(hits):
    return [round(later[0] - earlier[0], 1) for earlier, later in zip(hits, hits[1:])]

# ---- Potato Mine ----
a, b, c, d = still(0, 4.9), still(0, 4.5), still(0, 5.1), still(1, 4.5)
g = new(a, b, c, d)
p = put(g, 0, 4, "potatomine")
p.health = p.max_health = 1e9
run(g, 13.9)
ok("Potato Mine: not armed for 14 s, and looks like it", g.grid[0][4] is p and g.look(p) == 1 and lost(a) == 0)
for zombie in (a, b, c, d):
    zombie.health = 3000
    zombie.stunned = 0
run(g, 0.1)
ok("Potato Mine: then 1800 to all zombies on its tile only, and used up", [z.health for z in (a, b, c, d)] == [1200, 1200, 3000, 3000] and g.grid[0][4] is None)
g = new(walking(0, 4.9))
p = put(g, 0, 4, "potatomine")
run(g, 1)
ok("Potato Mine: can be eaten before that", p.health == 200)
g = new()
p = put(g, 0, 4, "potatomine")
run(g, 60)
ok("Potato Mine: stays until a zombie comes", g.grid[0][4] is p and g.look(p) == 0)

# ---- Cabbage-pult ----
near, far = still(0, 5), still(0, 7)
g = new(near, far, still(1, 5))
put(g, 0, 0, "cabbagepult")
hits = hit_times(g, near, 10)
ok(f"Cabbage-pult: 40 every 3 s to the first zombie {hits}", [hit for _, hit in hits] == [40, 40, 40] and gaps(hits) == [3, 3] and lost(far) == 0)

# ---- Split Pea ----
front, back = still(0, 6), still(0, 1)
g = new(front, back)
put(g, 0, 4, "splitpea")
g.tick()
ok("Split Pea: 1 pea forward and 2 backward", sorted(p.speed for p in g.projectiles) == [-1.5, -1.5, 1.5])
run(g, 1.4)
ok("Split Pea: again after 1.4 s", len(g.projectiles) + (lost(front) + lost(back)) / 20 == 6)
run(g, 12.4)
ok(f"Split Pea: hurts the back twice as much {lost(front), lost(back)}", lost(front) >= 140 and abs(lost(back) - 2 * lost(front)) <= 40)
for x, speeds in ((6, [1.5]), (1, [-1.5, -1.5])):
    g = new(still(0, x), still(1, 1), still(1, 6))
    put(g, 0, 4, "splitpea")
    g.tick()
    ok(f"Split Pea: only shoots to the side of the zombie {speeds}", [p.speed for p in g.projectiles] == speeds)

# ---- Chili Bean ----
g = new(still(0, 6))
p = put(g, 0, 4, "chilibean")
run(g, 5)
ok("Chili Bean: does nothing by itself", g.grid[0][4] is p and not g.projectiles and not g.effects)
biter, same, around, outside, below = walking(1, 4.99), still(1, 4.8), walking(0, 5.95), walking(1, 6.3), walking(3, 5)
same.stunned = 0
same.x = 5.2
g = new(biter, same, around, outside, below)
put(g, 1, 4, "chilibean")
run(g, 0.1)
ok("Chili Bean: the zombie that bites it dies, and it is used up", biter not in g.zombies and biter.health <= 0 and g.grid[1][4] is None)
ok("Chili Bean: gas stuns the others in 3 x 3, without damage", same.stunned > 0 and around.stunned > 0 and outside.stunned == below.stunned == 0 and len(g.zombies) == 4 and lost(same) == lost(around) == 0)
x = around.x
run(g, 7.4)
held = around.x == x
run(g, 0.2)
ok("Chili Bean: for 7.5 s", held and around.x < x)

# ---- Pea Pod ----
z = still(0, 6)
g = new(z)
for heads in range(1, 6):
    sun_before = 9999 - 125
    p = put(g, 0, 2, "peapod")
    ok(f"Pea Pod: {heads} heads for 125 sun more", p.count == heads and g.look(p) == heads - 1 and g.sun == sun_before and g.recharge[p.type] == 50)
    p.timer = 0
    p.health = 10
    g.projectiles = []
    g.tick()
    ok(f"Pea Pod: {heads} peas at once", len(g.projectiles) == heads and all(pea.row == 0 and 0 < pea.y < 1 for pea in g.projectiles))
g.recharge = [0] * len(g.plant_names)
ok("Pea Pod: not more than 5 heads", not g.can_place(0, 2, p.type))
hits = hit_times(g, z, 10)
ok(f"Pea Pod: 100 every 1.4 s {hits[:3]}", {hit for _, hit in hits} == {100} and set(gaps(hits)) == {1.4})
g = new()
p = put(g, 0, 2, "peapod")
p.health = 10
p.timer = 7
q = put(g, 0, 2, "peapod")
ok("Pea Pod: another head fills its health, but does not make it shoot sooner", q.health == 300 and q.timer == 7 and g.grid[0][2] is q)
put(g, 0, 3, "wallnut")
g.recharge = [0] * len(g.plant_names)
ok("Pea Pod: not on other plants, and others not on it", not g.can_place(0, 3, q.type) and not g.can_place(0, 2, g.plant_names.index("wallnut")))

env = training_environemnt(level="level_1")
env.reset(seed=1)
g = env.game
pea_pod = g.plant_names.index("peapod")
g.choose(pea_pod)
g.start()
allowed, counts = [], []
for _ in range(6):
    g.sun, g.recharge[pea_pod] = 999, 0
    action = 1 + (2 * g.cols + 3) * env.choices + pea_pod + 1
    allowed.append(bool(env.action_masks()[action]))
    observation = env.step(action)[0]
    counts.append(round(float(observation["plant_count_grid"][2, 3]), 1))
ok(f"Pea Pod: the AI can add heads, and sees them {counts}", allowed == [True] * 5 + [False] and counts == [0.2, 0.4, 0.6, 0.8, 1, 1])

window = Window(training_environemnt(level="level_1"))
window.controls.playing = True
g = window.env.game
g.choose(pea_pod)
g.start()
for _ in range(2):
    g.sun, g.recharge[pea_pod] = 999, 0
    for position in (renderer.seed_packet(0).center, (renderer.LAWN_LEFT + 3 * window.size + 60, 60)):
        window.controls.click(position, window.screen, g, window.size)
ok("Pea Pod: a person can add heads by clicking", g.grid[0][3].count == 2 and window.controls.selected is None)

# ---- Lightning Reed ----
# The closest one is a lane down. The next ones are 1 and 2 cells further on, and there are 3 targets at most.
a, b, c, d = still(3, 4), still(3, 5), still(2, 6.5), still(4, 7)
behind = still(2, 0)
g = new(a, b, c, d, behind)
put(g, 2, 2, "lightningreed")
g.tick()
ok(f"Lightning Reed: 10 to 3 zombies, starting with the closest {[lost(z) for z in (a, b, c, d, behind)]}", [lost(z) for z in (a, b, c, d, behind)] == [10, 10, 10, 0, 0] and len(g.effects) == 3 and not g.projectiles)
hits = hit_times(g, a, 5)
ok(f"Lightning Reed: every 1.4 s {hits}", hits == [(1.4, 10), (2.8, 10), (4.2, 10)])
a, b = still(2, 5), still(2, 7.1)
g = new(a, b)
put(g, 2, 2, "lightningreed")
g.tick()
ok("Lightning Reed: does not jump further than 2 cells", (lost(a), lost(b)) == (10, 0))
b.x = 7
run(g, 1.4)
ok("Lightning Reed: but does jump 2 cells", (lost(a), lost(b)) == (20, 10))
g = new(still(0, 5), still(4, 5), still(2, 0.5))
put(g, 2, 2, "lightningreed")
g.tick()
ok("Lightning Reed: waits for a zombie ahead in its own lane or the ones next to it", not g.effects and all(lost(z) == 0 for z in g.zombies))

# ---- Melon-pult ----
middle, side, corner, far, below = still(1, 5), still(1, 5.8), still(0, 4.2), still(1, 7.1), still(3, 5)
g = new(middle, side, corner, far, below)
put(g, 1, 0, "melonpult")
hits = hit_times(g, middle, 9)
ok(f"Melon-pult: 80 every 2.9 s {hits}", [hit for _, hit in hits][:2] == [80, 80] and set(gaps(hits)) == {2.9})
shots = len(hits)
ok("Melon-pult: 40 to the others in 3 x 3", [lost(z) for z in (side, corner, far, below)] == [40 * shots, 40 * shots, 0, 0])
ok("Melon-pult: does not chill", side.chilled == middle.chilled == 0)

# ---- Tall-nut ----
g = new(walking(0, 4.9))
p = put(g, 0, 4, "tallnut")
run(g, 79.9)
alive = g.grid[0][4] is p
run(g, 0.2)
ok("Tall-nut: 8000 health lasts 80 s against one zombie", p.max_health == 8000 and alive and g.grid[0][4] is None)

# ---- Winter Melon ----
middle, side, corner, far, below = still(1, 5), still(1, 5.8), still(0, 4.2), still(1, 7.1), still(3, 5)
g = new(middle, side, corner, far, below)
put(g, 1, 0, "wintermelon")
hits = hit_times(g, middle, 9)
ok(f"Winter Melon: 80 every 2.9 s {hits}", [hit for _, hit in hits][:2] == [80, 80] and set(gaps(hits)) == {2.9})
shots = len(hits)
ok("Winter Melon: 40 to the others in 3 x 3", [lost(z) for z in (side, corner, far, below)] == [40 * shots, 40 * shots, 0, 0])
ok("Winter Melon: chills everything it hits, and nothing else", all(z.chilled > 0 for z in (middle, side, corner)) and far.chilled == below.chilled == 0)
z = walking(1, 5)
g = new(z)
p = put(g, 1, 0, "wintermelon")
hit_times(g, z, 10, stop=True)
g.lose(p)
x = z.x
run(g, 9.9)
slow = x - z.x
x = z.x
run(g, 1)
ok(f"Winter Melon: half speed for 10 s ({slow:.2f} cells, then {x - z.x:.2f} in 1 s)", close(slow, 9.9 * 0.2 / 2) and close(x - z.x, 0.2))
z.chilled = 50
g.damage(z, 1, thaws=True)
ok("Winter Melon: fire ends the chill", z.chilled == 0)

# ---- Laser Bean ----
ahead = [still(2, x) for x in (3.2, 5, 7.5, 9)]
others = [still(2, 0.5), still(1, 5), still(3, 5)]
g = new(*ahead, *others)
put(g, 2, 2, "laserbean")
g.tick()
ok("Laser Bean: 40 at once to every zombie ahead in its lane, up to the edge", [lost(z) for z in ahead] == [40] * 4 and not g.projectiles and [e.kind for e in g.effects] == ["beam"])
hits = hit_times(g, ahead[0], 6)
ok(f"Laser Bean: every 2.8 s {hits}, and never the others", hits == [(2.8, 40), (5.6, 40)] and all(lost(z) == 0 for z in others))

# ---- Citron ----
near, far = still(0, 5), still(0, 6)
near.health = far.health = 9000
g = new(near, far)
p = put(g, 0, 2, "citron")
run(g, 9.4)
ok("Citron: has to charge for 9.5 s after planting", not g.projectiles and g.look(p) == 1)
run(g, 0.2)
ok("Citron: then shoots", len(g.projectiles) == 1 and g.look(p) == 1)
hits = hit_times(g, near, 25)
ok(f"Citron: 800 to one zombie every 9.5 s {hits}", [hit for _, hit in hits] == [800] * 3 and gaps(hits) == [9.5, 9.5] and far.health == 9000)
g = new(still(1, 5))
p = put(g, 0, 2, "citron")
run(g, 20)
waits = not g.projectiles and g.look(p) == 0
g.zombies.append(still(0, 7))
g.tick()
ok("Citron: keeps its shot until there is a zombie", waits and len(g.projectiles) == 1)

# ---- Infi-nut ----
z = walking(0, 4.9)
g = new(z)
p = put(g, 0, 4, "infinut")
run(g, 5)
ok("Infi-nut: loses health like any plant, and shows it", p.max_health == 2000 and p.health == 1500 and g.look(p) == 1)
z.x = 8.9
run(g, 14.9)
early = p.health
run(g, 0.1)
ok("Infi-nut: whole again after 15 s without damage", early == 1500 and p.health == 2000 and g.look(p) == 0)
z.x = 4.9
run(g, 1)
z.x = 8.9
run(g, 10)
z.x = 4.9
run(g, 1)
z.x = 8.9
run(g, 14.9)
early = p.health
run(g, 0.1)
ok("Infi-nut: every bite starts the 15 s again", early == 1800 and p.health == 2000)
g = new(walking(0, 4.9))
p = put(g, 0, 4, "infinut")
run(g, 20.1)
ok("Infi-nut: can still be eaten in 20 s", g.grid[0][4] is None)
