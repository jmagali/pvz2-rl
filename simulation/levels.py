"""Makes up random levels, so that training does not repeat the same one.

Every level is in one of the worlds, and only has the zombies and the special features of that world. They are listed in
attributes/worlds.json and attributes/zombies. Zombies come in waves, like in the real game. The numbers follow the wave
tables of hard levels late in their world and a few easy ones, from plantsvszombies.wiki.gg. The wiki doesn't say how much
time passes between waves, so all the times are guesses.
"""
import math
import numpy as np
from simulation.attributes import LEVEL_WORLDS, load_attributes
from simulation.challenges import add_challenges
from simulation.elements import ELEMENTS

# Zombies in the easiest and hardest levels. Most levels are closer to the hardest.
ZOMBIES = 30, 95
WAVES = 10, 20
# How many zombies a wave has on average. This keeps a level with few zombies from having many waves, and the other way around.
ZOMBIES_PER_WAVE = 3, 7.5
# The last wave always has a flag, and the others are spread evenly
MOST_FLAGS = 4
WAVES_PER_FLAG = 3          # At least
# How many times as big a wave with a flag is as the waves around it
FLAG_SIZE = 2, 3
# Size of the first wave compared to the ones late in the level. It grows evenly in between.
FIRST_SIZE = 0.25
# Waves without a flag are randomly smaller or bigger, by up to this share
SIZE_CHANGE = 0.4

# How many kinds of special zombies come to the easiest and the hardest levels. Real levels also have only some of those of
# their world. "share" in the stats of a zombie says how common it is in all the real levels of its world together.
SPECIAL_ZOMBIES = 2, 7
# As a level goes on, plain zombies get rarer, and the others more common: these are the first and the last wave, compared
# to the shares in worlds.json. In easy levels the strong ones are rarer.
PLAIN_CHANGE, CONEHEAD_CHANGE, BUCKETHEAD_CHANGE = (1.7, 0.6), (0.4, 1.3), (0, 1.7)
EASY_STRONG = 0.4
# A special zombie can come from its "from" on. That moves back by this much in the easiest levels. It takes this part of a
# level until it is as common as it gets, starting at a third of that.
EASY_LATER = 0.25
SPECIAL_GROWS = 0.3
# Zombies with more health than this count as strong
STRONG = 1000

# All times are in seconds, and guesses. The longest level has its last wave at 415 seconds.
FIRST_WAVE = 20, 35         # When the first wave comes
WAVE_GAP = 15, 20           # From one wave to the next
WAVE_LENGTH = 5             # All zombies of a wave arrive within this time

# In Big Wave Beach, how many columns from the right the water can reach
TIDE_LINE = 4, 7
# In some of them the tide never moves, like on the first day there. In the others it can change with every wave, from
# TIDE columns up to the tide line. Now and then it is low for a few waves. These numbers follow day 30.
STEADY_WATER = 0.25
TIDE = 3
TIDE_STAYS = 0.3            # How often the next wave leaves the tide as it is
LOW_TIDE, LOW_TIDE_WAVES, LOW_TIDE_CHANCE = 1, 3, 0.2

# Leads every wave with a flag, and is one of its zombies. It is as strong as a plain zombie.
FLAG_ZOMBIE = "flag"

# In worlds with graves, how many levels have them is in worlds.json: all of them in Ancient Egypt and 60% in Dark Ages. This
# is how many there are at the start, and how many columns can have them, counted from the right. The wiki doesn't say which
# columns, so that is a guess.
GRAVES = 3, 10
GRAVE_COLUMNS = 6
# In some of those levels more graves rise when certain waves come. The waves are a share of all waves, because in
# Dark Ages 18 it happens at waves 6 and 13 of 16.
RISING_LEVELS = 0.5
RISING_WAVES = 6 / 16, 13 / 16
RISING_GRAVES = 3, 6
# In some levels with graves, the wave after each of those (7 and 14 of 16) is a "Necromancy!" ambush: this many of its
# zombies come out of graves instead of from the right
AMBUSH_LEVELS = 0.5
AMBUSH_ZOMBIES = 4, 5

# The winds come together with some of the waves after this share of them, and this is how many of those have one. This
# follows days 14 and 28 there: 4 winds in 15 waves and 5 in 12, the first one with wave 5.
WIND_START = 0.3
WINDS = 1 / 3, 1 / 2
# None means that every wind blows over the whole lawn. The tables on the wiki list rows for each wind instead. To get that,
# say how many rows a wind hits and how often that happens: {1: 0.1, 2: 0.8, 4: 0.1} is like days 14 and 28.
WIND_ROWS = None
# With such rows, this is how often a wind blows over the same ones as the wind before
WIND_RETURNS = 0.5

# The music in Neon Mixtape Tour, which the abilities of many of its zombies need. Each level plays some of these, one at a
# time, and changes to another one every few waves, which is how the tables on the wiki look.
JAMS = "punk", "pop", "rap", "eight_bit", "metal"
JAM_KINDS = 2, 4
JAM_WAVES = 2, 4

# Sun at the start of every level, the same as in level_1
STARTING_SUN = 50

# How many zombies each wave has, and which waves have a flag
def random_waves(rng, zombies):
    fewest = max(WAVES[0], math.ceil(zombies / ZOMBIES_PER_WAVE[1]))
    most = min(WAVES[1], int(zombies / ZOMBIES_PER_WAVE[0]))
    waves = int(rng.integers(fewest, most + 1))
    flags = int(rng.integers(1, min(MOST_FLAGS, waves // WAVES_PER_FLAG) + 1))
    # Counted from 0, so the last wave is waves - 1
    flag_waves = {round(waves * i / flags) - 1 for i in range(1, flags + 1)}
    
    sizes = np.linspace(FIRST_SIZE, 1, waves)
    for i in range(waves):
        sizes[i] *= rng.uniform(*FLAG_SIZE) if i in flag_waves else rng.uniform(1 - SIZE_CHANGE, 1 + SIZE_CHANGE)
    # Every wave has at least one zombie, so the total can end up slightly different
    sizes = [max(round(size), 1) for size in sizes * zombies / sizes.sum()]
    sizes[-1] = max(sizes[-1], max(sizes[:-1]) + 1)
    return sizes, flag_waves

# How many graves there are at the start, and when others rise. It also marks the zombies that come out of them.
def random_graves(rng, waves, spawns, ambushes):
    graves = {"start": int(rng.integers(GRAVES[0], GRAVES[1] + 1)), "rising": []}
    if rng.random() < RISING_LEVELS:
        for share in RISING_WAVES:
            wave = waves[round(share * len(waves)) - 1]
            graves["rising"].append({"time": wave["time"], "graves": int(rng.integers(RISING_GRAVES[0], RISING_GRAVES[1] + 1))})
    if rng.random() < AMBUSH_LEVELS:
        for share in RISING_WAVES:
            start = waves[round(share * len(waves))]["time"]
            ambushes.append({"time": start, "kind": "necromancy"})
            wave = [spawn for spawn in spawns if start <= spawn["time"] < start + WAVE_GAP[0]]
            # The last ones in the list, so that whoever leads a wave still walks in from the right
            for spawn in wave[-int(rng.integers(AMBUSH_ZOMBIES[0], AMBUSH_ZOMBIES[1] + 1)):]:
                spawn["grave"] = True
    return graves

# "tides" has how many columns are under water from each wave on. The first one also counts before that wave.
def random_water(rng, waves):
    line = int(rng.integers(TIDE_LINE[0], TIDE_LINE[1] + 1))
    tides = [line]
    moves = rng.random() >= STEADY_WATER
    while len(tides) < waves:
        if not moves or rng.random() < TIDE_STAYS:
            tides.append(tides[-1])
        elif tides[-1] != LOW_TIDE and rng.random() < LOW_TIDE_CHANCE:
            tides += [LOW_TIDE] * LOW_TIDE_WAVES
        else:
            tides.append(int(rng.choice([tide for tide in range(TIDE, line + 1) if tide != tides[-1]])))
    return {"tide_line": line, "tides": tides[:waves]}

# When the cold winds come, and which rows they hit
def random_winds(rng, waves, rows):
    late = waves[round(len(waves) * WIND_START):]
    number = max(round(len(late) * rng.uniform(*WINDS)), 1)
    winds = []
    for i in sorted(rng.choice(len(late), number, replace=False)):
        hit = list(range(rows))
        if WIND_ROWS and winds and rng.random() < WIND_RETURNS:
            hit = winds[-1]["rows"]
        elif WIND_ROWS:
            most = min(int(rng.choice(list(WIND_ROWS), p=list(WIND_ROWS.values()))), rows)
            hit = sorted(int(row) for row in rng.choice(rows, most, replace=False))
        winds.append({"time": late[i]["time"], "rows": list(hit)})
    return winds

# When which music plays. The first one starts together with the level.
def random_jams(rng, waves):
    kinds = [str(jam) for jam in rng.choice(JAMS, int(rng.integers(JAM_KINDS[0], JAM_KINDS[1] + 1)), replace=False)]
    jams, wave = [{"time": 0, "jam": kinds[0]}], int(rng.integers(JAM_WAVES[0], JAM_WAVES[1] + 1))
    while wave < len(waves):
        jams.append({"time": waves[wave]["time"], "jam": kinds[len(jams) % len(kinds)]})
        wave += int(rng.integers(JAM_WAVES[0], JAM_WAVES[1] + 1))
    return jams

# The special zombies of a level, as {name: how common it is compared to the shares in worlds.json}
def random_specials(rng, zombie_types, world, hardness):
    shares = {name: stats["share"] for name, stats in zombie_types.items() if stats["world"] == world and stats["share"]}
    if not shares:
        return {}
    fewest, most = SPECIAL_ZOMBIES
    number = min(round(fewest + (most - fewest) * hardness), len(shares))
    names = list(shares)
    # The square root brings the rare ones in more often than their share. They are then just as rare within the level.
    chances = np.array([shares[name] ** 0.5 for name in names])
    chosen = [names[i] for i in sorted(rng.choice(len(names), number, replace=False, p=chances / chances.sum()))]
    # Fewer kinds come more often, so that a level has as many special zombies as the real ones
    scale = sum(shares.values()) / sum(shares[name] for name in chosen)
    # But a single rare kind must not take over a whole level
    return {name: shares[name] * min(scale, 3) for name in chosen}

# How common each zombie is in a wave, where progress goes from 0 for the first wave to 1 for the last
def wave_mix(zombie_types, specials, mix, progress, hardness):
    changes = {"basic": PLAIN_CHANGE, "conehead": CONEHEAD_CHANGE, "buckethead": BUCKETHEAD_CHANGE}
    shares = {name: mix[name] * (first + (last - first) * progress) for name, (first, last) in changes.items()}
    for name, share in specials.items():
        start = zombie_types[name]["from"] + EASY_LATER * (1 - hardness) * (1 - zombie_types[name]["from"])
        if progress >= start:
            shares[name] = share * min(1 / 3 + (progress - start) / SPECIAL_GROWS, 1) * 1.4
    for name in shares:
        if zombie_types[name]["max_health"] > STRONG:
            shares[name] *= EASY_STRONG + (1 - EASY_STRONG) * hardness
    return shares

# The names of the zombies of one wave. Zombies that arrive together are one entry: (name, how many).
def random_wave(rng, zombie_types, shares, size):
    wave, counts = [], {}
    while size > 0:
        names = [name for name in shares if zombie_types[name]["most"] is None or counts.get(name, 0) < zombie_types[name]["most"]]
        chances = np.array([shares[name] for name in names])
        name = names[rng.choice(len(names), p=chances / chances.sum())]
        group = zombie_types[name]["group"]
        together = int(rng.integers(group[0], group[1] + 1)) if group else 1
        # The share is about single zombies, so a group comes that much less often
        if group and rng.random() > 1 / together:
            continue
        wave.append((name, together))
        counts[name] = counts.get(name, 0) + 1
        size -= together
    return wave

# For "challenge" in random_level: an ordinary level
NO_CHALLENGE = "none"
# "Only selected levels will give zombies carrying plant food" in a Last Stand. How many is a guess.
LAST_STAND_FOOD = 0.3

# Returns a level in the same format as levels.json, and also when each wave comes. The same rng state always gives the same
# level. Without a world, it picks one. "challenge" is one of CHALLENGES, and without it
# some levels get a random one. zombie_types are the stats from load_attributes("zombies").
def random_level(rng, zombie_types, rows=5, cols=9, world=None, challenge=None):
    if world is None:
        world = LEVEL_WORLDS[rng.integers(len(LEVEL_WORLDS))]
    features = load_attributes("worlds")[world]
    # 0 is the easiest level and 1 the hardest. The square root makes hard levels more common.
    hardness = rng.random() ** 0.5
    sizes, flag_waves = random_waves(rng, ZOMBIES[0] + (ZOMBIES[1] - ZOMBIES[0]) * hardness)
    specials = random_specials(rng, zombie_types, world, hardness)
    
    waves, spawns = [], []
    time = rng.uniform(*FIRST_WAVE)
    for i, size in enumerate(sizes):
        waves.append({"time": round(time, 1), "flag": i in flag_waves})
        if i in flag_waves:
            # Comes first: the others arrive at the same time at the earliest, and are listed after it
            spawns.append({"time": waves[-1]["time"], "zombie": FLAG_ZOMBIE})
            size -= 1
        # The first wave is always plain zombies, because there has been no time to prepare for others
        shares = wave_mix(zombie_types, specials, features["mix"], i / (len(sizes) - 1), hardness) if i else {"basic": 1}
        for name, together in random_wave(rng, zombie_types, shares, size):
            spawn = {"time": round(waves[-1]["time"] + rng.uniform(0, WAVE_LENGTH), 1), "zombie": name}
            if together > 1:
                spawn["row"] = int(rng.integers(rows))
            spawns += [dict(spawn) for _ in range(together)]
        time += rng.uniform(*WAVE_GAP)
    
    level = {
        "world": world,
        "starting_sun": STARTING_SUN,
        "sky_sun_amount": 50,
        "sky_sun_interval": round(rng.uniform(7, 12), 1),
        "waves": waves,
        "spawns": spawns
    }
    # Only levels that have something special mention it, which is also what tells whether Grave Buster can come along
    if "night" in features:
        level["night"] = True
        level["sky_sun_amount"] = 0
    if rng.random() < features.get("graves", 0):
        level["graves"] = random_graves(rng, waves, spawns, level.setdefault("ambushes", []))
    if "water" in features:
        level["water"] = random_water(rng, len(waves))
    if "wind" in features:
        level["wind"] = random_winds(rng, waves, rows)
    if "jams" in features:
        level["jams"] = random_jams(rng, waves)
    # First, so that the special tiles stay clear of what it puts on the lawn
    if challenge != NO_CHALLENGE:
        add_challenges(rng, level, rows, cols, zombie_types, challenge)
    # The other special things of this world, as {name: in how many levels}
    for name, chance in features.get("elements", {}).items():
        if name in ELEMENTS and rng.random() < chance:
            ELEMENTS[name]["make"](rng, level, rows, cols, zombie_types)
    # Only needed to keep their tiles apart
    level.pop("taken", None)
    # "food" is how often a wave has a glowing zombie, which leaves plant food. It is the average of all real levels of a world.
    for wave in waves:
        if rng.random() < features["food"] * (LAST_STAND_FOOD if "last_stand" in level else 1):
            its_zombies = [spawn for spawn in spawns if wave["time"] <= spawn["time"] <= wave["time"] + WAVE_LENGTH]
            its_zombies[rng.integers(len(its_zombies))]["food"] = True
    return level
