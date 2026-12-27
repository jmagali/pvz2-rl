"""Makes up random levels, so that training does not repeat the same one.

Zombies come in waves, like in the real game. The numbers follow the wave tables of hard levels late in their
world and a few easy ones, from plantsvszombies.wiki.gg. The wiki doesn't say how much time passes between
waves, so all the times are guesses.
"""
import math
import numpy as np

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

# Share of coneheads and bucketheads at the start, halfway and at the end of a level. The rest is plain zombies.
# With these, levels of more than 62 zombies have about the same mix as the hard ones on the wiki.
# Our game doesn't have the special zombies of the real levels, so others with roughly the same health take their place:
# a conehead for each special zombie (usually at least as strong as a conehead), a plain zombie for an imp,
# a buckethead (1290) for a knight (1790), 2 bucketheads for a brickhead (2390) and 3 for a gargantuar (3600).
EASY_CONEHEADS, HARD_CONEHEADS = (0, 0.25, 0.5), (0.4, 0.65, 0.6)
EASY_BUCKETHEADS, HARD_BUCKETHEADS = (0, 0, 0.05), (0, 0.15, 0.27)

# All times are in seconds, and guesses. The longest level has its last wave at 415 seconds.
FIRST_WAVE = 20, 35         # When the first wave comes
WAVE_GAP = 15, 20           # From one wave to the next
WAVE_LENGTH = 5             # All zombies of a wave arrive within this time

# Share of the levels that have water, like Big Wave Beach, and how many columns from the right it can reach there
WATER_LEVELS = 0.25
TIDE_LINE = 4, 7
# In some of them the tide never moves, like on the first day there. In the others it can change with every wave, from
# TIDE columns up to the tide line. Now and then it is low for a few waves. These numbers follow day 30.
STEADY_WATER = 0.25
TIDE = 3
TIDE_STAYS = 0.3            # How often the next wave leaves the tide as it is
LOW_TIDE, LOW_TIDE_WAVES, LOW_TIDE_CHANCE = 1, 3, 0.2

# Leads every wave with a flag, and is one of its zombies. It is as strong as a plain zombie.
FLAG_ZOMBIE = "flag"

# The share of levels that are at night, like Dark Ages, the only world where it is night. No sun falls from the sky then, and daytime plants that make sun stay at home.
NIGHT_SHARE = 0.25

# Share of the levels with graves: at night (Dark Ages), and by day (Ancient Egypt) on levels without water. Then how many those have at the start, and how many columns can have them, counted from the
# right. The wiki doesn't say which columns, so that is a guess.
NIGHT_GRAVES = 0.6
DAY_GRAVES = 0.2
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

# Share of the levels with cold winds, like Frostbite Caves. They come only by day, without water and without graves.
COLD_LEVELS = 0.15
# The winds come together with some of the waves after this share of them, and this is how many of those have one. This
# follows days 14 and 28 there: 4 winds in 15 waves and 5 in 12, the first one with wave 5.
WIND_START = 0.3
WINDS = 1 / 3, 1 / 2
# None means that every wind blows over the whole lawn. The tables on the wiki list rows for each wind instead. To get that,
# say how many rows a wind hits and how often that happens: {1: 0.1, 2: 0.8, 4: 0.1} is like days 14 and 28.
WIND_ROWS = None
# With such rows, this is how often a wind blows over the same ones as the wind before
WIND_RETURNS = 0.5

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
def random_graves(rng, waves, spawns):
    graves = {"start": int(rng.integers(GRAVES[0], GRAVES[1] + 1)), "rising": []}
    if rng.random() < RISING_LEVELS:
        for share in RISING_WAVES:
            wave = waves[round(share * len(waves)) - 1]
            graves["rising"].append({"time": wave["time"], "graves": int(rng.integers(RISING_GRAVES[0], RISING_GRAVES[1] + 1))})
    if rng.random() < AMBUSH_LEVELS:
        for share in RISING_WAVES:
            start = waves[round(share * len(waves))]["time"]
            wave = [spawn for spawn in spawns if start <= spawn["time"] < start + WAVE_GAP[0]]
            # The last ones in the list, so that whoever leads a wave still walks in from the right
            for spawn in wave[-int(rng.integers(AMBUSH_ZOMBIES[0], AMBUSH_ZOMBIES[1] + 1)):]:
                spawn["grave"] = True
    return graves

# The share of a zombie type this far into the level, where 0 is the first wave and 1 the last
def share_at(progress, hardness, easy, hard):
    easy, hard = (np.interp(progress, (0, 0.5, 1), shares) for shares in (easy, hard))
    return easy + (hard - easy) * hardness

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

# Returns a level in the same format as levels.json, and also when each wave comes. The same rng state always gives the same level.
# Only levels with graves have "graves", which is also what tells whether Grave Buster can come along.
# A higher night_share gives more night levels. The levels by day keep their mix of water, graves and cold winds.
def random_level(rng, zombie_types, rows=5, night_share=NIGHT_SHARE):
    # 0 is the easiest level and 1 the hardest. The square root makes hard levels more common.
    hardness = rng.random() ** 0.5
    sizes, flag_waves = random_waves(rng, ZOMBIES[0] + (ZOMBIES[1] - ZOMBIES[0]) * hardness)
    # From weak to strong
    others = [name for name in zombie_types if name != FLAG_ZOMBIE]
    plain, conehead, buckethead = sorted(others, key=lambda name: zombie_types[name]["max_health"])
    
    waves, spawns = [], []
    time = rng.uniform(*FIRST_WAVE)
    for i, size in enumerate(sizes):
        waves.append({"time": round(time, 1), "flag": i in flag_waves})
        
        progress = i / (len(sizes) - 1)
        coneheads = share_at(progress, hardness, EASY_CONEHEADS, HARD_CONEHEADS)
        bucketheads = share_at(progress, hardness, EASY_BUCKETHEADS, HARD_BUCKETHEADS)
        
        if i in flag_waves:
            # Comes first: the others arrive at the same time at the earliest, and are listed after it
            spawns.append({"time": waves[-1]["time"], "zombie": FLAG_ZOMBIE})
            size -= 1
        for _ in range(size):
            pick = rng.random()
            # The first wave is always plain zombies, because there has been no time to prepare for others
            if i == 0 or pick >= coneheads + bucketheads:
                name = plain
            else:
                name = buckethead if pick < bucketheads else conehead
            spawns.append({"time": round(waves[-1]["time"] + rng.uniform(0, WAVE_LENGTH), 1), "zombie": name})
        time += rng.uniform(*WAVE_GAP)
    
    level = {
        "starting_sun": STARTING_SUN,
        "sky_sun_amount": 50,
        "sky_sun_interval": round(rng.uniform(7, 12), 1),
        "waves": waves,
        "spawns": spawns
    }
    # Only levels that have something special mention it. As in the real game, only graves can come together with the night,
    # and graves, water and cold winds are never in the same level.
    night = rng.random() < night_share
    if night:
        level["night"] = True
        level["sky_sun_amount"] = 0
    elif rng.random() < WATER_LEVELS / (1 - NIGHT_SHARE):
        level["water"] = random_water(rng, len(waves))
    if "water" not in level and rng.random() < (NIGHT_GRAVES if night else DAY_GRAVES):
        level["graves"] = random_graves(rng, waves, spawns)
    plain_levels = (1 - NIGHT_SHARE - WATER_LEVELS) * (1 - DAY_GRAVES)
    if not night and "water" not in level and "graves" not in level and rng.random() < COLD_LEVELS / plain_levels:
        level["wind"] = random_winds(rng, waves, rows)
    return level
