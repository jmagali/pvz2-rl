"""Portals. In the second half of some levels of Modern Day, portals to the other worlds open on the lawn, and a few special zombies
of that world come out one after the other. Nothing says beforehand that there will be any."""
from simulation.elements.shared import free_tiles, pick
from simulation.pieces import Tile, to_ticks

# How many levels have this many portals, out of the 12 real ones that have any. They mostly have 1 to 4.
NUMBER = {1: 3, 2: 3, 3: 3, 4: 2, 6: 1}
# What comes out of them. Two of the worlds have two sets.
ZOMBIES = {
    "ancient_egypt": (("pharaoh", "tomb_raiser", "tomb_raiser", "ra"), ("explorer",) * 3),
    "pirate_seas": (("seagull", "seagull", "pirate_captain", "barrel_roller"),),
    "wild_west": (("poncho", "pianist", "prospector"),),
    "far_future": (("shield_zombie", "robo_cone", "mecha_football"), ("jetpack", "conehead", "robo_cone")),
    "dark_ages": (("jester",) * 3,),
    "big_wave_beach": (("surfer", "surfer", "octo"),),
    "frostbite_caves": (("weasel_hoarder", "hunter"),),
    "lost_city": (("excavator", "excavator", "parasol"),),
    "neon_mixtape_tour": (("mc_zomb", "mc_zomb", "breakdancer"),),
    "jurassic_marsh": (("jurassic_imp", "jurassic_imp", "bully"),)
}
COLUMNS = 3, 9
# How many seconds until the first zombie, between two of them, and until it closes after the last one. Guesses.
OPENING, BETWEEN, CLOSING = 1.5, 2.5, 1.5

def make(rng, level, rows, cols, zombie_types):
    waves = level["waves"]
    level["portals"] = []
    for row, col in free_tiles(rng, level, pick(rng, NUMBER), rows, *COLUMNS):
        sets = ZOMBIES[str(rng.choice(list(ZOMBIES)))]
        zombies = [name for name in sets[int(rng.integers(len(sets)))] if name in zombie_types]
        time = waves[int(rng.integers(len(waves) // 2, len(waves)))]["time"]
        # The zombies of a set come in a random order
        level["portals"].append({"time": time, "row": row, "col": col, "zombies": [str(name) for name in rng.permutation(zombies)]})
    level["portals"].sort(key=lambda portal: portal["time"])

def start(game):
    game.coming_portals = list(game.level["portals"])
    game.open_portals = 0

# A plant in the way jumps to a random free tile, or is lost if there is none
def bounce(game, row, col):
    plant = game.grid[row][col]
    if plant is None:
        return
    free = [
        (to_row, to_col) for to_row in range(game.rows) for to_col in range(game.cols)
        if (to_row, to_col) != (row, col) and game.is_free(to_row, to_col) and game.can_stand(to_row, to_col, plant.type)
    ]
    if free:
        game.move_plant(plant, *free[int(game.rng.integers(len(free)))])
    else:
        game.crush(plant)

def open_portal(game, portal):
    row, col = portal["row"], portal["col"]
    # A grave keeps it closed
    if (row, col) in game.graves:
        game.open_portals -= 1
        return
    bounce(game, row, col)
    game.tiles[row, col] = Tile("portal", row, col)
    for wait, name in zip((OPENING, *[BETWEEN] * len(portal["zombies"])), portal["zombies"]):
        for _ in range(to_ticks(wait)):
            yield
        game.add_zombie(name, row, col + 0.2)
    for _ in range(to_ticks(CLOSING)):
        yield
    del game.tiles[row, col]
    game.open_portals -= 1

def tick(game):
    while game.coming_portals and game.ticks >= to_ticks(game.coming_portals[0]["time"]):
        # It counts from now on, because it only opens in the next tick
        game.open_portals += 1
        game.let_run(open_portal(game, game.coming_portals.pop(0)))

def pending(game):
    return bool(game.coming_portals or game.open_portals)

RULES = {"make": make, "start": start, "tick": tick, "pending": pending}
