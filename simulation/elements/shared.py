"""What several elements do."""
import numpy as np

# Picks one of the keys, where the values say how common each is
def pick(rng, chances):
    shares = np.array(list(chances.values()), dtype=float)
    return list(chances)[int(rng.choice(len(shares), p=shares / shares.sum()))]

# Random tiles, as (row, column), from the first column up to but without the last one. They stay clear of the special tiles
# that the level has already. There can be fewer of them than asked for.
def free_tiles(rng, level, number, rows, first, last):
    taken = level.setdefault("taken", [])
    free = [(row, col) for row in range(rows) for col in range(first, last) if [row, col] not in taken]
    chosen = [free[i] for i in rng.choice(len(free), min(number, len(free)), replace=False)] if free else []
    taken += [list(tile) for tile in chosen]
    return chosen

# ---- Ambushes ----

# Lets zombies of some waves come in a different way than from the right. "times" and "sizes" are the fewest and most ambushes in
# a level and zombies in one of them, and "zombies" says how common each kind is in it. They take the place of others in that
# wave, so that a level doesn't get more zombies than it should have. Returns the numbers of the waves.
def make_ambushes(rng, level, name, times, sizes, zombies, zombie_types):
    waves, ambushes = level["waves"], level.setdefault("ambushes", [])
    taken = {ambush["time"] for ambush in ambushes}
    # Nothing is ready for one in the first wave
    free = [i for i in range(1, len(waves)) if waves[i]["time"] not in taken]
    zombies = {kind: share for kind, share in zombies.items() if kind in zombie_types}
    if not free or not zombies:
        return []
    chosen = sorted(int(i) for i in rng.choice(free, min(int(rng.integers(times[0], times[1] + 1)), len(free)), replace=False))
    for i in chosen:
        time, end = waves[i]["time"], waves[i + 1]["time"] if i + 1 < len(waves) else float("inf")
        size = int(rng.integers(sizes[0], sizes[1] + 1))
        # Whoever leads a wave with a flag still walks in from the right, and so does at least one zombie of any other wave
        others = [spawn for spawn in level["spawns"] if time <= spawn["time"] < end][1:]
        # Those with a row belong to a group, which stays together
        others = [spawn for spawn in others if "row" not in spawn]
        gone = {id(spawn) for spawn in others[max(len(others) - size, 0):]}
        level["spawns"][:] = [spawn for spawn in level["spawns"] if id(spawn) not in gone]
        level["spawns"] += [{"time": time, "zombie": pick(rng, zombies), "ambush": name} for _ in range(size)]
        ambushes.append({"time": time, "kind": name})
    ambushes.sort(key=lambda ambush: ambush["time"])
    return chosen

# ---- Storms ----

# The columns to which a storm takes zombies. The wiki says that they come "through your defenses", and up to the third column
# in the hardest levels, so this is a guess.
STORM_COLUMNS = 3, 6

# The storm takes the zombie along, see "storm" in pieces.py
def arrive_in_storm(game, zombie, spawn):
    zombie.storm = int(game.rng.integers(STORM_COLUMNS[0], STORM_COLUMNS[1] + 1)) + 0.4
