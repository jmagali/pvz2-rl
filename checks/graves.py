# Graves: where they are, what hurts them, and what the AI and a person can do with them
import sys; sys.path.insert(0,'.')
import numpy as np
import pygame
from simulation import levels
from simulation.game import *
from simulation.pieces import GRAVE_HEALTH, Grave, Zombie
from simulation.environment import training_environemnt
from learning.model import to_layers
from display import renderer
from display.window import Window

def ok(name, good):
    print("ok  " if good else "FAIL", name)

ALL = [(row, col) for row in range(5) for col in range(9)]

# An endless level with graves on these tiles, and without zombies of its own
def new(graves=(), zombies=(), seed=0):
    game = Game(5, 9, np.random.default_rng(seed))
    game.choose(0)
    game.start()
    game.chosen = list(range(len(game.plant_names)))
    game.spawns, game.next_spawn = [{"time": 99999, "zombie": "basic"}], 0
    game.zombies = list(zombies)
    game.level = {**game.level, "graves": {"start": len(graves)}}
    game.graves = {tile: Grave(*tile) for tile in graves}
    return game

def put(game, row, col, name):
    plant_type = game.plant_names.index(name)
    game.sun, game.recharge = 9999, [0] * len(game.plant_names)
    assert game.place(row, col, plant_type), name
    return game.grid[row][col]

def run(game, seconds):
    for _ in range(round(seconds * 10)):
        game.tick()

# Stays where it is
def still(row, x):
    return Zombie("buckethead", row, x, 1290, stunned=99999)

# What one attack of a plant costs these graves and zombies. It can only attack once.
def one_attack(name, graves, zombies=(), row=2, col=1, seconds=8):
    game = new(graves, zombies)
    stones = list(game.graves.values())
    plant = put(game, row, col, name)
    plant.timer = game.plant_types[plant.type]["fuse_time"] and 10 or 0
    for _ in range(round(seconds * 10)):
        game.tick()
        if plant.timer:
            plant.timer = 99999 if plant.timer > 10 else plant.timer
    return [GRAVE_HEALTH - grave.health for grave in stones], [1290 - zombie.health for zombie in zombies]

# ---- Levels ----

zombies = load_attributes("zombies")
made = [levels.random_level(np.random.default_rng(seed), zombies) for seed in range(2000)]
with_graves = [level for level in made if "graves" in level]
share = len(with_graves) / len(made)
ok(f"{share:.1%} of the levels have graves", abs(share - levels.NIGHT_SHARE * levels.NIGHT_GRAVES - (1 - levels.NIGHT_SHARE - levels.WATER_LEVELS) * levels.DAY_GRAVES) < 0.03)
ok("3 to 10 at the start", {level["graves"]["start"] for level in with_graves} == set(range(3, 11)))
seeds = [seed for seed, level in enumerate(made) if "graves" in level][:60]
starts = [Game(5, 9, np.random.default_rng(seed), "random") for seed in seeds]
ok("the lawn has that many, never in the first 3 columns", all(
    len(game.graves) == game.level["graves"]["start"] and min(col for _, col in game.graves) >= 3 for game in starts
))
ok("the same seed gives the same graves", all(
    list(Game(5, 9, np.random.default_rng(seed), "random").graves) == list(game.graves) for seed, game in zip(seeds, starts)
))

# ---- Graves that rise during a level ----

rising = [level for level in with_graves if level["graves"]["rising"]]
dark = [level for level in with_graves if "night" in level]
ok(f"{len(rising) / len(dark):.0%} of those at night get more later, and none by day", all(level in dark for level in rising) and abs(len(rising) / len(dark) - levels.RISING_LEVELS) < 0.07)
def rising_waves(level):
    return [[wave["time"] for wave in level["waves"]].index(rise["time"]) + 1 for rise in level["graves"]["rising"]]
ok("twice, 3 to 6 at a time", all(len(level["graves"]["rising"]) == 2 for level in rising)
   and {rise["graves"] for level in rising for rise in level["graves"]["rising"]} == {3, 4, 5, 6})
ok("at waves 6 and 13 of 16, like Dark Ages 18", all(rising_waves(level) == [6, 13] for level in rising if len(level["waves"]) == 16))
ok("never at the first or last wave", all(1 < wave < len(level["waves"]) for level in rising for wave in rising_waves(level)))

game = new([(2, 4)])
game.rising_graves = [{"time": 3, "graves": 4}, {"time": 5, "graves": 99}]
planted = [(row, col) for row, col in ALL if (row, col) != (2, 4) and col > 2 and (row + col) % 2]
for row, col in planted:
    put(game, row, col, "wallnut")
game.cover("lava", 0, 4, 0, blocks=True)
run(game, 2.9)
before = len(game.graves)
run(game, 0.1)
ok("they rise at their time", before == 1 and len(game.graves) == 5 and sum(grave.born == 30 for grave in game.graves.values()) == 4)
run(game, 2)
free = [tile for tile in ALL if tile[1] > 2 and tile not in planted and tile != (0, 4)]
ok("only on free tiles, and no more than fit", sorted(game.graves) == free and len(game.plants) == len(planted))
run(game, 5)
ok("and only once", not game.rising_graves)

# ---- Zombies that come out of graves ----

def ambushes(level):
    starts = [wave["time"] for wave in level["waves"]] + [9999]
    counts = [sum(spawn.get("grave", False) and start <= spawn["time"] < end for spawn in level["spawns"]) for start, end in zip(starts, starts[1:])]
    sizes = [sum(start <= spawn["time"] < end for spawn in level["spawns"]) for start, end in zip(starts, starts[1:])]
    return {wave + 1: (count, sizes[wave]) for wave, count in enumerate(counts) if count}
haunted = [level for level in with_graves if ambushes(level)]
ok(f"{len(haunted) / len(with_graves):.0%} of the levels with graves have ambushes", abs(len(haunted) / len(with_graves) - levels.AMBUSH_LEVELS) < 0.06)
ok("two waves, 4 or 5 zombies or the whole wave", all(
    len(ambushes(level)) == 2 and all(count in (4, 5) or count == size < 4 for count, size in ambushes(level).values()) for level in haunted
))
ok("waves 7 and 14 of 16, like Dark Ages 18", all(list(ambushes(level)) == [7, 14] for level in haunted if len(level["waves"]) == 16))
ok("no other level has any", not any(ambushes(level) for level in made if "graves" not in level))

game = new([(2, 4), (3, 7)])
game.spawns = [{"time": 1, "zombie": "basic", "grave": True}, {"time": 1, "zombie": "basic"}, {"time": 9999, "zombie": "basic"}]
run(game, 1)
risen, walked = game.zombies
place = risen.x
ok("one rises from a grave, and the other comes from the right", (risen.row, int(risen.x)) in game.graves and walked.x > 8.9)
run(game, 0.9)
held = risen.x == place
run(game, 0.1)
ok("it can't move for 1 second, and then walks", held and risen.x < place)
game = new()
game.spawns = [{"time": 1, "zombie": "basic", "grave": True}, {"time": 9999, "zombie": "basic"}]
run(game, 1)
ok("without a grave it comes from the right", len(game.zombies) == 1 and game.zombies[0].x > 8.9 and not game.zombies[0].rising)
risen = Zombie("basic", 2, 4.2, 190, rising=10)
game = new([(2, 4)], [risen])
game.charm(risen)
run(game, 1)
ok("a charmed zombie doesn't wait", risen in game.allies and risen.x > 4.2)

# Every level ends in a win when enough zombies die, wherever they come from
won = []
for level in with_graves[:150]:
    game = Game(5, 9, np.random.default_rng(0))
    game.level, game.spawns = level, sorted(level["spawns"], key=lambda spawn: spawn["time"])
    game.rising_graves = list(level["graves"]["rising"])
    game.add_graves(level["graves"]["start"])
    game.choose(0)
    game.start()
    seen = 0
    while game.status == PLAYING:
        game.tick()
        for zombie in game.zombies:
            seen += 1
            zombie.health = 0
    won.append(game.status == WON and seen == len(level["spawns"]))
ok("the number of zombies stays the same, and the level can be won", all(won))

# ---- Shots ----

ok("a pea is stopped by a grave", one_attack("peashooter", [(2, 4)], [still(2, 6)]) == ([20], [0]))
ok("a zombie in front of the grave is hit first", one_attack("peashooter", [(2, 6)], [still(2, 4)]) == ([0], [20]))
ok("lobbed shots fly over graves to a zombie", one_attack("cabbagepult", [(2, 4)], [still(2, 6)]) == ([0], [40]))
ok("and hit the closest grave without one", one_attack("cabbagepult", [(2, 4), (2, 6)]) == ([40, 0], []))
ok("a grave in another row is left alone", one_attack("peashooter", [(1, 4)]) == ([0], []) == one_attack("cabbagepult", [(1, 4)]))
ok("a grave counts as one of a boomerang's 3 targets, there and back",
   one_attack("bloomerang", [(2, 4)], [still(2, 5), still(2, 6), still(2, 7)]) == ([40], [40, 40, 0]))
ok("splash on graves, also next to the zombie that was hit", one_attack("melonpult", [(1, 4), (2, 6)], [still(2, 5.1)]) == ([40, 40], [80]))
ok("and on zombies next to a grave", one_attack("melonpult", [(2, 4)], [still(1, 4.2)]) == ([80], [40]))
ok("butter and corn", all(one_attack("kernelpult", [(2, 4)])[0][0] in (30, 40) for _ in range(5)))

game = new([(2, 4)])
put(game, 2, 1, "peashooter")
run(game, 70)
ok("a grave falls apart after 700 damage, and then nobody shoots", not game.graves and not game.projectiles)
put(game, 2, 4, "peashooter")
ok("and something can be planted there", game.grid[2][4] is not None)

# ---- Other attacks ----

ok("Laser Bean goes through all of them", one_attack("laserbean", [(2, 4), (2, 6), (1, 4)], [still(2, 5)]) == ([40, 40, 0], [40]))
ok("Snapdragon reaches 3 rows and 2 cells", one_attack("snapdragon", [(1, 3), (2, 3), (3, 3), (2, 4)]) == ([30, 30, 30, 0], []))
game = new([(1, 4), (3, 6), (2, 7), (4, 5)])
put(game, 2, 5, "cherrybomb")
run(game, 1.1)
ok("Cherry Bomb clears 3 x 3 cells", sorted(game.graves) == [(2, 7), (4, 5)])
ok("Split Pea shoots at graves on both sides", one_attack("splitpea", [(2, 3), (2, 7)], col=5) == ([40, 20], []))
ok("only a grave behind it", one_attack("splitpea", [(2, 3)], col=5) == ([40], []))
ok("Pea Pod", one_attack("peapod", [(2, 4)]) == ([20], []))
ok("Lightning Reed hits the closest grave", one_attack("lightningreed", [(1, 4), (2, 5)]) == ([10, 0], []))
ok("but only without zombies in front of it", one_attack("lightningreed", [(2, 3)], [still(2, 6)]) == ([0], [10]))
game = new([(2, 5)], [still(2, 7.5)])
cannon = put(game, 2, 1, "coconutcannon")
game.fire(2, 1)
run(game, 2)
ok("a coconut is stopped too, and still splashes", not game.graves and game.zombies[0].health == 1290)
game = new([(2, 5)], [still(1, 6)])
put(game, 2, 1, "coconutcannon")
game.fire(2, 1)
run(game, 2)
ok("onto a zombie next to it", game.zombies[0].health == 990)

# ---- Zombies ----

walker = Zombie("basic", 2, 6.0, 190)
game, open_lawn = new([(2, 4)], [walker]), new([], [Zombie("basic", 2, 6.0, 190)])
run(game, 15)
run(open_lawn, 15)
ok("zombies walk past graves", walker.x == open_lawn.zombies[0].x < 4 and game.graves[2, 4].health == GRAVE_HEALTH)
game = new([(2, 4)], [Zombie("basic", 2, 3, 190)])
game.mowers[2].moving = True
run(game, 3)
ok("lawn mowers too", not game.zombies and len(game.graves) == 1)

# ---- Planting ----

game = new([(2, 4)])
refused = [name for name, stats in zip(game.plant_names, game.plant_types) if stats["needs"] != "graves" and not game.fits(2, 4, game.plant_names.index(name))]
others = [name for name, stats in zip(game.plant_names, game.plant_types) if stats["needs"] != "graves"]
ok(f"none of the {len(others)} other plants can go on a grave", refused == others)

buster = game.plant_names.index("gravebuster")
ok("Grave Buster only goes on graves", [tile for tile in ALL if game.fits(*tile, buster)] == [(2, 4)])
plant = put(game, 2, 4, "gravebuster")
ok("costs nothing, and can come again after 10 seconds", game.sun == 9999 and game.recharge[buster] == 100)
ok("and only one at a time", not game.fits(2, 4, buster) and not game.is_free(2, 4))
run(game, 3.9)
before = game.grid[2][4] is plant and (2, 4) in game.graves
run(game, 0.1)
ok("after 4 seconds both are gone", before and not game.graves and not game.plants and game.is_free(2, 4))
eater = Zombie("basic", 2, 4.6, 190)
game = new([(2, 4)], [eater])
put(game, 2, 4, "gravebuster")
run(game, 2.9)
bitten = len(game.plants) == 1 and eater.eating
run(game, 0.2)
ok("zombies can eat it in 3 seconds, and the grave stays", bitten and not game.plants and len(game.graves) == 1)
game = new([(2, 4)])
put(game, 2, 4, "gravebuster")
run(game, 1)
game.remove(2, 4)
run(game, 5)
ok("digging it up saves the grave", len(game.graves) == 1)
game = new([(2, 4)])
put(game, 2, 4, "gravebuster")
game.damage_grave(game.graves[2, 4], 700)
run(game, 4)
ok("no trouble when something else destroys the grave first", not game.graves and not game.plants)

# ---- The AI ----

levels.NIGHT_GRAVES = levels.DAY_GRAVES = 0
env = training_environemnt(level="random")
env.reset(seed=0)
ok("Grave Buster stays home without graves", not env.action_masks()[env.first_choose_action + buster] and not env.game.choose(buster))

levels.WATER_LEVELS, levels.NIGHT_GRAVES, levels.DAY_GRAVES = 0, 1, 1
env = training_environemnt(level="random")
for seed in range(3):
    obs = env.reset(seed=seed)[0]
    chance = np.random.default_rng(seed)
    good = env.action_masks()[env.first_choose_action + buster]
    env.game.choose(buster)
    for _ in range(300):
        mask = env.action_masks()
        placing = mask[1:env.first_choose_action].reshape(5, 9, -1)
        for row, col in env.game.graves:
            good &= not any(placing[row, col, plant + 1] for plant in env.game.chosen if env.game.plant_types[plant]["needs"] != "graves")
        good &= all(obs["grave_health_grid"][tile] == (np.float32(env.game.graves[tile].health / GRAVE_HEALTH) if tile in env.game.graves else 0) for tile in ALL)
        good &= all(values.min() >= 0 and values.max() <= 1 for values in obs.values())
        good &= any(np.array_equal(layer, obs["grave_health_grid"]) for layer in to_layers(obs))
        good &= not placing[..., buster + 1].any() or [tile for tile in ALL if placing[(*tile, buster + 1)]] == sorted(tile for tile in env.game.graves if env.game.grid[tile[0]][tile[1]] is None)
        obs, _, over, cut, _ = env.step(chance.choice(np.flatnonzero(mask)))
        if over or cut:
            break
    ok("the AI sees the graves, and can only plant Grave Buster on them", good)

# ---- A person at the window ----

window = Window(env)
def click(position):
    pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=position, button=1))
    window.play_step(0)
def tile_middle(row, col):
    return renderer.LAWN_LEFT + col * window.size + window.size // 2, row * window.size + window.size // 2

pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_p, unicode=""))
window.play_step(0)
game = env.game
peashooter = game.plant_names.index("peashooter")
game.choose(peashooter)
game.choose(buster)
game.start()
game.sun = 1000
grave = next(iter(game.graves))
free = next(tile for tile in ALL if game.is_free(*tile))
click(renderer.seed_packet(0).center)
click(tile_middle(*grave))
ok("a click on a grave plants nothing and keeps the plant in hand", game.grid[grave[0]][grave[1]] is None and window.controls.selected == peashooter)
click(tile_middle(*free))
ok("a click on a free tile plants it", game.grid[free[0]][free[1]] is not None and window.controls.selected is None)
click(renderer.seed_packet(1).center)
click(tile_middle(*next(tile for tile in ALL if game.is_free(*tile))))
ok("Grave Buster stays in hand on grass", window.controls.selected == buster)
click(tile_middle(*grave))
ok("and goes on a grave", game.grid[grave[0]][grave[1]].type == buster and window.controls.selected is None)
click(renderer.shovel_button(window.screen).center)
click(tile_middle(*grave))
click(renderer.shovel_button(window.screen).center)
click(tile_middle(*grave))
ok("the shovel can't take a grave away", grave in game.graves)

# Plants with their own rules for shooting also aim at graves when there is no zombie
def shoots_at_grave(name,night=False):
    g=Game(5,9,np.random.default_rng(0)); g.choose(0); g.start(); g.chosen=list(range(len(g.plant_names))); g.spawns=[{'time':9999,'zombie':'basic'}]; g.next_spawn=0; g.sun=9999
    grave=Grave(2,6); g.graves[2,6]=grave; N=g.plant_names
    if night: g.place(1,1,N.index('moonflower'))
    assert g.place(2,1,N.index(name)); [g.tick() for _ in range(150)]
    return grave.health<700
for name,night in (('bowlingbulb',False),('redstinger',False),('peanut',False),('dusklobber',False),('nightshade',True)): ok(f'{name} shoots at graves',shoots_at_grave(name,night))
