# Cold winds: when they come, how they freeze plants, and how plants get out of the ice
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation import levels
from simulation.game import *
from simulation.pieces import FROST_STAGES, ICE_HEALTH, Ice, Zombie
from simulation.environment import training_environemnt
from learning.model import to_layers
import pygame
from display import renderer
from display.window import Window
from simulation import challenges

# Only normal levels
challenges.SPECIAL_LEVELS = 0

def ok(name, good):
    print("ok  " if good else "FAIL", name)

# An endless cold level without zombies of its own. "winds" are the times at which it blows, over these rows.
def new(winds=(), rows=range(5), zombies=(), seed=0):
    game = Game(5, 9, np.random.default_rng(seed))
    game.choose(0)
    game.start()
    game.chosen = list(range(len(game.plant_names)))
    game.spawns, game.next_spawn = [{"time": 99999, "zombie": "basic"}], 0
    game.zombies = list(zombies)
    game.winds = [{"time": time, "rows": list(rows)} for time in winds]
    game.level = {**game.level, "wind": list(game.winds), "sky_sun_amount": 0}
    return game

def put(game, row, col, name):
    plant_type = game.plant_names.index(name)
    game.sun, game.recharge = 9999, [0] * len(game.plant_names)
    assert game.place(row, col, plant_type), name
    return game.grid[row][col]

def run(game, seconds):
    for _ in range(round(seconds * 10)):
        game.tick()

def stats_of(name):
    game = new()
    return game.plant_types[game.plant_names.index(name)]

def encase(game, plant, health=ICE_HEALTH):
    game.ice[plant.row, plant.col] = Ice(plant.row, plant.col, health)

# Stays where it is, and can't bite
def still(row, x):
    return Zombie("buckethead", row, x, 1290, stunned=99999)

# ---- Levels ----

zombies = load_attributes("zombies")
def make(number):
    return [levels.random_level(np.random.default_rng(seed), zombies, world=LEVEL_WORLDS[seed % 11]) for seed in range(number)]
made = make(3000)
cold = [level for level in made if "wind" in level]
ok("exactly the levels in Frostbite Caves are cold", all(("wind" in level) == (level["world"] == "frostbite_caves") for level in made))
ok("never at night, and never with water or graves", not any(key in level for level in cold for key in ("night", "water", "graves")))
times = [[wave["time"] for wave in level["waves"]] for level in cold]
places = [[waves.index(wind["time"]) for wind in level["wind"]] for level, waves in zip(cold, times)]
ok("every wind comes with a wave of its own, in order", all(sorted(set(place)) == place for place in places))
ok("not before 30% of the waves", all(place[0] >= round(len(waves) * 0.3) for place, waves in zip(places, times)))
late = [len(waves) - round(len(waves) * 0.3) for waves in times]
ok(f"then on a third to half of them: {min(map(len, places))} to {max(map(len, places))} winds", all(round(n / 3) <= len(place) <= round(n / 2) for n, place in zip(late, places)))
ok("a wind blows over the whole lawn", all(wind["rows"] == [0, 1, 2, 3, 4] for level in cold for wind in level["wind"]))
ok("the same seed gives the same winds", [level.get("wind") for level in make(300)] == [level.get("wind") for level in made[:300]])
levels.WIND_ROWS = {1: 0.1, 2: 0.8, 4: 0.1}
per_row = [level for level in make(3000) if "wind" in level]
levels.WIND_ROWS = None
ok("only which rows they hit depends on WIND_ROWS", [level["waves"] for level in per_row] == [level["waves"] for level in cold])
winds = [wind["rows"] for level in per_row for wind in level["wind"]]
share = {number: sum(len(rows) == number for rows in winds) / len(winds) for number in (1, 2, 4)}
ok(f"with rows: 1, 2 or 4 of them, mostly 2: {share[1]:.0%}, {share[2]:.0%}, {share[4]:.0%}", share[2] > 0.7 and share[1] > 0.05 and share[4] > 0.05 and abs(sum(share.values()) - 1) < 1e-9)
ok("each row at most once per wind", all(rows == sorted(set(rows)) and 0 <= rows[0] and rows[-1] < 5 for rows in winds))
pairs = [a["rows"] == b["rows"] for level in per_row for a, b in zip(level["wind"], level["wind"][1:])]
ok(f"and often the same ones as the wind before: {sum(pairs) / len(pairs):.0%}", 0.45 < sum(pairs) / len(pairs) < 0.7)

# ---- Freezing ----

game = new([5, 10, 15, 20])
plants = [put(game, row, 1, "wallnut") for row in range(5)]
stages = []
for _ in range(4):
    run(game, 5)
    stages.append([(plant.frost, game.is_frozen(plant)) for plant in plants])
ok("three winds until a plant is in ice, on the whole lawn", stages == [[(1, False)] * 5, [(2, False)] * 5, [(0, True)] * 5, [(0, True)] * 5])
ok("a fourth one changes nothing, and none of them does damage", all(ice.health == 600 for ice in game.ice.values()) and all(plant.health == plant.max_health for plant in plants))
game = new([1, 2, 3], rows=[1, 3])
[put(game, row, 1, "wallnut") for row in range(5)]
run(game, 3)
ok("a wind over some rows leaves the others alone", sorted(game.ice) == [(1, 1), (3, 1)])
game = new([1], zombies=[walker := Zombie("basic", 2, 8.0, 190)])
other = new(zombies=[free := Zombie("basic", 2, 8.0, 190)])
run(game, 5); run(other, 5)
ok("zombies don't feel the wind", walker.x == free.x and walker.health == 190)
game = new([1])
plant = put(game, 2, 1, "wallnut")
run(game, 60)
ok("frost stays", plant.frost == 1)

# Everything a plant does in 60 seconds, with this much frost on it
def work(name, frost):
    target = still(2, 4)
    game = new(zombies=[target])
    target.health = 1e6
    plant = put(game, 2, 1, name)
    plant.frost = frost
    if frost == FROST_STAGES:
        plant.frost = 0
        encase(game, plant, 1e9)
    before = game.sun
    run(game, 60)
    return 1e6 - target.health, game.sun - before
for name in ("peashooter", "sunflower", "melonpult"):
    ok(f"{name} works as usual with frost on it, and not at all in ice", work(name, 0) == work(name, 1) == work(name, 2) != (0, 0) and work(name, 3) == (0, 0))

# ---- In the ice ----

def quiet(name, zombies, **changes):
    game = new(zombies=zombies)
    plant = put(game, 2, 4, name)
    for key, value in changes.items():
        setattr(plant, key, value)
    encase(game, plant)
    health = [zombie.health for zombie in zombies]
    run(game, 3)
    return (plant in game.plants, [zombie.health for zombie in zombies] == health, plant, game)
for name in ("potatomine", "iceberglettuce", "springbean", "tanglekelp", "stallia", "lavaguava", "squash", "chardguard", "ghostpepper", "spikeweed", "celerystalker", "stunion", "snapdragon", "kiwibeast", "bonkchoy", "sweetpotato", "grimrose", "nightshade", "homingthistle", "magnetshroom", "phatbeet", "cherrybomb"):
    if name == "tanglekelp":
        continue
    held, unhurt, plant, game = quiet(name, [Zombie("basic", 2, 4.5, 190), still(2, 5.2), still(1, 5.1)], timer=0)
    ok(f"{name} does nothing in ice", held and unhurt and game.zombies[2].row == 1 and game.zombies[1].x == 5.2)
game = new()
plant = put(game, 2, 1, "coconutcannon")
encase(game, plant)
ok("a person can't fire a cannon in ice", not game.fire(2, 1) and not game.projectiles)

game = new()
puff = put(game, 2, 1, "puffshroom")
run(game, 30)
encase(game, puff)
run(game, 100)
alive = puff in game.plants
game.damage_obstacle(game.ice[2, 1], 600)
run(game, 29)
still_there = puff in game.plants
run(game, 1.1)
ok("time stands still: Puff-shroom has the rest of its 60 seconds after that", alive and still_there and puff not in game.plants)
game = new()
sun_shroom = put(game, 2, 1, "sunshroom")
encase(game, sun_shroom)
run(game, 100)
ok("and Sun-shroom doesn't grow", game.look(sun_shroom) == 0)

game = new()
pod = put(game, 2, 1, "peapod")
pea_pod = game.plant_names.index("peapod")
pod.frost = 2
pod = put(game, 2, 1, "peapod")
ok("a new head on a Pea Pod keeps its frost", pod.count == 2 and pod.frost == 2)
encase(game, pod)
ok("and a frozen one can't get a head", not game.fits(2, 1, pea_pod) and not game.tiles_for(pea_pod)[2][1])
game = new()
flower, shadow = put(game, 2, 1, "moonflower"), put(game, 2, 2, "nightshade")
rule = game.plant_types[flower.type]["makes"]
normal = rule(game, flower)
from simulation.plant_rules.modern_day import has_power
power = has_power(game, shadow)
encase(game, shadow)
lonely = rule(game, flower)
game.ice.clear()
encase(game, flower)
ok("shadow plants and Moonflower don't help each other from inside the ice", power and lonely == game.plant_types[flower.type]["sun_amount"] < normal and not has_power(game, shadow))
def fence(freeze):
    target = still(2, 3.2)
    game = new(zombies=[target])
    pair = put(game, 2, 1, "electriccurrant"), put(game, 2, 6, "electriccurrant")
    if freeze is not None:
        encase(game, pair[freeze])
    run(game, 5)
    return 1290 - target.health
ok("a fence needs two Electric Currants without ice", (fence(None), fence(0), fence(1)) == (200, 0, 0))
game = new()
gold = put(game, 2, 1, "goldleaf")
plant = put(game, 2, 1, "wallnut")
run(game, 0.1)
encase(game, plant)
start = game.sun
run(game, 100)
ok("gold gives nothing under a plant in ice", game.sun == start)

# ---- Getting out ----

# What one attack does to the ice of a plant
def on_ice(name, tile=(2, 4), row=2, col=1, zombies=()):
    game = new(zombies=zombies)
    encase(game, put(game, *tile, "wallnut"))
    ice = game.ice[tile]
    plant = put(game, row, col, name)
    plant.timer = game.plant_types[plant.type]["fuse_time"] and 10 or 0
    for _ in range(80):
        game.tick()
        if plant.timer:
            plant.timer = 99999 if plant.timer > 10 else plant.timer
    return ICE_HEALTH - ice.health, [1290 - zombie.health for zombie in zombies]
ok("plants shoot at ice when there is no zombie", on_ice("peashooter") == (20, []) and on_ice("cabbagepult") == (40, []) and on_ice("lightningreed") == (10, []) and on_ice("peapod") == (20, []))
ok("straight shots are stopped by it", on_ice("peashooter", zombies=[still(2, 6)]) == (20, [0]))
ok("lobbed ones fly over it to a zombie", on_ice("cabbagepult", zombies=[still(2, 6)]) == (0, [40]))
ok("Split Pea frees what is behind it", on_ice("splitpea", col=7)[0] == 40)
ok("splash and areas reach it too", on_ice("melonpult", tile=(1, 4), zombies=[still(2, 4.2)]) == (40, [80]) and on_ice("snapdragon", tile=(1, 3)) == (30, []) and on_ice("laserbean") == (40, []))
ok("ice in another row is left alone", on_ice("peashooter", tile=(1, 4)) == (0, []))
game = new()
encase(game, put(game, 2, 4, "wallnut"))
put(game, 2, 5, "squash"); put(game, 1, 4, "cherrybomb")
run(game, 1.1)
ok("a big explosion breaks it, and the plant inside is fine", not game.ice and game.grid[2][4].health == game.grid[2][4].max_health)

game = new([1])
flower = put(game, 2, 4, "sunflower")
run(game, 0.5)
encase(game, flower, 20)
put(game, 2, 1, "peashooter")
start = game.sun
run(game, 0.1); waiting = game.sun
while game.ice: game.tick()
run(game, 0.1)
ok("a freed Sunflower gives its sun right away, and has no frost", waiting == start and game.sun == start + 50 and flower.frost == 0)
now = game.sun
run(game, 10)
ok("and then waits as long as always", game.sun == now)

def eat(name):
    eater = Zombie("basic", 2, 4.5, 190)
    game = new(zombies=[eater])
    plant = put(game, 2, 4, name)
    encase(game, plant)
    bite = game.zombie_types["basic"]["damage_per_second"]
    run(game, 600 / bite - 0.1)
    before = game.is_frozen(plant) and plant.health == plant.max_health and eater.eating and eater.x == 4.5
    run(game, 0.2)
    return before and not game.ice, plant, game, eater
broken, plant, game, eater = eat("wallnut")
run(game, 1)
ok("a zombie bites the ice first and then the plant", broken and plant.health < plant.max_health)
broken, plant, game, eater = eat("spikeweed")
run(game, 1)
ok("it can't walk over a Spikeweed in ice, but it can when that is free", broken and eater.x < 4.5)
game = new()
encase(game, put(game, 2, 4, "wallnut"))
ok("digging up the plant takes the ice along", game.remove(2, 4) and not game.ice and game.is_free(2, 4))

# ---- Fire ----

FIRE = {"pepperpult", "firepeashooter", "snapdragon", "cherrybomb", "jalapeno", "lavaguava"}
ok("these are the fire plants", {name for name in game.plant_names if stats_of(name)["fire"]} - {"hotpotato"} == FIRE and stats_of("hotpotato")["fire"])
game = new()
for col, name in enumerate(sorted(FIRE)):
    put(game, 2, col, name)
put(game, 2, 8, "wallnut")
[game.blow([2]) for _ in range(4)]
ok("they never get frost", sorted(game.ice) == [(2, 8)] and not any(plant.frost for plant in game.plants))

for name in ("pepperpult", "firepeashooter", "snapdragon"):
    game = new()
    put(game, 2, 4, name)
    frosty, frozen, far = put(game, 1, 3, "wallnut"), put(game, 3, 5, "wallnut"), put(game, 2, 6, "wallnut")
    frosty.frost = far.frost = 2
    encase(game, frozen)
    seen = []
    # Without its attacks, which hurt ice as well
    game.grid[2][4].timer = 99999
    for seconds in (5.9, 0.1, 6, 5.9, 0.1):
        run(game, seconds)
        seen.append((frosty.frost, round(game.ice[3, 5].health) if game.is_frozen(frozen) else 0))
    ok(f"{name} takes away a stage of frost or a third of the ice every 6 s, in 3 x 3 tiles", seen == [(2, 600), (1, 400), (0, 200), (0, 200), (0, 0)] and frozen.frost == 0 and far.frost == 2)
game = new()
game.level.pop("wind")
put(game, 2, 4, "snapdragon")
run(game, 6)
ok("there is no warmth on other levels", not game.effects)

def explosion(name):
    game = new()
    put(game, 2, 4, name)
    for tile in ((1, 3), (2, 0), (2, 5), (4, 4)):
        encase(game, put(game, *tile, "wallnut"))
    put(game, 3, 4, "wallnut").frost = 2
    if name == "lavaguava":
        game.zombies = [Zombie("basic", 2, 4.5, 190)]
    run(game, 1.1)
    return sorted(game.ice), game.grid[3][4].frost
ok("explosions of fire end all frost and ice in their area", explosion("cherrybomb") == explosion("lavaguava") == ([(2, 0), (4, 4)], 0) and explosion("jalapeno") == ([(1, 3), (4, 4)], 2))

# ---- Hot Potato ----

game = new()
POTATO = game.plant_names.index("hotpotato")
frozen, frosty = put(game, 2, 4, "sunflower"), put(game, 1, 1, "wallnut")
frosty.frost = 2
encase(game, frozen)
places = [(row, col) for row in range(5) for col in range(9) if game.fits(row, col, POTATO)]
ok("Hot Potato only goes on a plant in ice", places == [(2, 4)] == [(row, col) for row, line in enumerate(game.tiles_for(POTATO)) for col, good in enumerate(line) if good])
put(game, 2, 4, "hotpotato")
ok("costs nothing, comes back after 10 s, and only one fits on a block", game.sun == 9999 and game.recharge[POTATO] == 100 and not game.fits(2, 4, POTATO) and game.grid[2][4] is frozen)
run(game, 1.2)
half = game.ice[2, 4].health
run(game, 1.2)
before = game.is_frozen(frozen) and game.tops[2][4] is not None
run(game, 0.1)
ok(f"melts the ice in 2.5 s, evenly: {half:.0f} left after 1.2 s", abs(half - 600 * 13 / 25) < 0.01 and before and not game.ice)
ok("then it is used up, and the plant is free without frost and gives its sun", game.tops[2][4] is None and game.grid[2][4] is frozen and frozen.frost == 0 and game.sun == 9999 + 50)
game = new()
encase(game, put(game, 2, 4, "wallnut"), 90)
put(game, 2, 4, "hotpotato")
run(game, 2.4); there = bool(game.ice)
run(game, 0.1)
ok("that takes just as long when the ice is damaged", there and not game.ice)
game = new()
encase(game, put(game, 2, 4, "wallnut"))
put(game, 2, 4, "hotpotato")
game.blow([2])
game.damage_obstacle(game.ice[2, 4], 600)
ok("it is also used up when something else breaks the ice", game.tops[2][4] is None and not game.ice)
encase(game, game.grid[2][4])
put(game, 2, 4, "hotpotato")
first = game.remove(2, 4) and game.tops[2][4] is None and game.is_frozen(game.grid[2][4])
ok("the shovel takes the potato first, and then the plant", first and game.remove(2, 4) and game.is_free(2, 4) and not game.ice)

def crowd(number):
    eaters = [Zombie("basic", 2, 4.5, 190) for _ in range(number)]
    game = new(zombies=eaters)
    plant = put(game, 2, 4, "wallnut")
    encase(game, plant)
    put(game, 2, 4, "hotpotato")
    run(game, 2.4)
    early = game.tops[2][4], game.ice.get((2, 4))
    run(game, 0.1)
    return early, game.is_frozen(plant), plant.health == plant.max_health
(potato, ice), frozen, whole = crowd(1)
ok("a zombie bites the potato first, but one alone is too slow to stop it", potato is not None and potato.health == 300 - 24 * 10 and ice and not frozen)
(potato, ice), frozen, whole = crowd(2)
ok("two zombies eat it in time, and the ice stays", potato is None and ice and frozen and whole)

# Takes away sliders and frozen plants, which could be on any tile
def clear(game):
    game.tiles, game.ice, game.elements, game.zombies = {}, {}, [], []
    game.grid = [[None] * game.cols for _ in range(game.rows)]

env = training_environemnt(level="random")
for seed in range(1000):
    env.reset(seed=seed)
    if "wind" in env.game.level:
        break
game = env.game
ok("the AI can bring it to a cold level", env.action_masks()[env.first_choose_action + POTATO])
game.chosen = [game.plant_names.index("sunflower"), POTATO]
game.start()
clear(game)
game.place(2, 4, game.chosen[0])
action = 1 + (2 * 9 + 4) * env.choices + POTATO + 1
early = env.action_masks()[action]
encase(game, game.grid[2][4])
allowed = np.flatnonzero(env.action_masks()).tolist()
env.step(action)
for _ in range(3):
    env.step(0)
seen = env.get_observations()
ok("its only move is on the ice", not early and allowed == [0, action] and game.tops[2][4] is not None)
ok("it sees both plants on that tile, and the ice melting", seen["plant_position_grid"][2, 4, game.chosen].tolist() == [1, 1] and 0 < seen["ice_health_grid"][2, 4] < 1 and seen["plant_frost_grid"][2, 4] == 1)

# ---- What the AI and a person see ----

env = training_environemnt(level="random")
seed = next(seed for seed in range(1000) if "wind" in made[seed])
env.reset(seed=next(seed for seed in range(1000) if env.reset(seed=seed) and "wind" in env.game.level))
game = env.game
seen = env.get_observations()
ok("a cold level is announced before choosing plants", seen["cold"][0] == 1 and not seen["windy_rows"].any())
[game.choose(game.plant_names.index(name)) for name in ("sunflower", "wallnut", "peashooter")]
game.start()
clear(game)
game.spawns, game.next_spawn = [{"time": 99999, "zombie": "basic"}], 0
game.winds = [{"time": 5, "rows": [1, 2]}, {"time": 6, "rows": [0, 1, 2, 3, 4]}]
game.sun = 9999
game.place(1, 1, game.plant_names.index("wallnut")); game.place(4, 3, game.plant_names.index("peashooter"))
warnings = []
for _ in range(70):
    game.tick()
    warnings.append(env.get_observations()["windy_rows"].tolist())
ok("a wind is seen coming 2 seconds before", warnings[28] == [0] * 5 and warnings[29] == warnings[38] == [0, 1, 1, 0, 0] and warnings[39] == warnings[58] == [1] * 5 and warnings[59] == [0] * 5)
seen = env.get_observations()
ok("the stage of frost of each plant", abs(seen["plant_frost_grid"][1, 1] - 2 / 3) < 1e-6 and abs(seen["plant_frost_grid"][4, 3] - 1 / 3) < 1e-6 and seen["plant_frost_grid"].sum() < 1.01)
game.blow([1])
game.ice[1, 1].health = 150
seen = env.get_observations()
ok("and the ice", seen["plant_frost_grid"][1, 1] == 1 and abs(seen["ice_health_grid"][1, 1] - 1 / 3) < 1e-6)
ok("the network gets all of it", len(to_layers(seen)) == len(to_layers(env.reset(seed=1)[0])))

# ---- Clicking ----

env.reset = lambda **_: None
window = Window(env)
window.controls.playing = True
game = env.game
game.auto_collect = False
game.status, game.zombies = PLAYING, []
def click(place):
    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=place, button=1))
    window.play_step(0)
def tile(row, col):
    return renderer.LAWN_LEFT + col * window.size + 60, row * window.size + 60
game.chosen, game.recharge, game.sun = [POTATO], [0] * len(game.plant_names), 0
game.grid[1][2] = game.grid[1][3] = None
game.ice.clear()
encase(game, game.put(1, 2, game.plant_names.index("wallnut")))
game.put(1, 3, game.plant_names.index("wallnut"))
click(renderer.seed_packet(0).center)
click(tile(1, 3))
ok("a click on a plant without ice keeps the potato in hand", window.controls.selected == POTATO)
click(tile(1, 2))
ok("and a click on one in ice puts it there", window.controls.selected is None and game.tops[1][2] is not None)
