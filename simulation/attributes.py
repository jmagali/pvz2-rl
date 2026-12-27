"""Reads the stats of the plants, zombies, worlds and levels from the attributes folder."""
import json
from functools import lru_cache
from pathlib import Path

ATTRIBUTES = Path(__file__).parent.parent / "attributes"

# Each world has a file with its plants in attributes/plants. A plant's number is its position in all of these
# files together, in this order, so adding a plant also changes the numbers of the plants in later worlds.
WORLDS = (
    "players_house", "ancient_egypt", "pirate_seas", "wild_west", "far_future", "dark_ages", "big_wave_beach",
    "frostbite_caves", "lost_city", "neon_mixtape_tour", "jurassic_marsh", "modern_day", "gem_plants"
)
# The worlds that have levels, in the order in which they follow each other
LEVEL_WORLDS = WORLDS[1:-1]
# The folder with the zombies that come in every world
SHARED = "shared"

# How fast zombies walk, in cells per second. These are the names that the game's almanac and the wiki use.
SPEEDS = {
    "none": 0, "creeper": 1 / 7.5, "stiff": 1 / 6.75, "basic": 1 / 5, "hungry": 1 / 3.75, "speedy": 1 / 2.5, "flighty": 1 / 0.5
}

# What a zombie in attributes/zombies does not mention. Times are in seconds, and distances in cells.
# Zombies that do something these can't describe have rules in zombie_rules.
ZOMBIE_DEFAULTS = {
    "world": None,              # Filled in with the name of its folder
    "speed": "basic",           # One of SPEEDS, or cells per second
    "damage_per_second": 100,   # While it eats
    # When random levels use it. Without a share it only comes with others, such as the imp of a gargantuar.
    "share": 0,                 # How common it is in the real levels of its world, out of about 100 zombies
    "from": 0,                  # How far a level has to be before the first one comes, from 0 to 1
    "most": None,               # The most of them in one wave
    "group": None,              # Fewest and most that arrive together in one row
    "ambush": False,            # Whether it only comes in an ambush, see simulation/elements
    # What it is made of
    "metal": False,             # Whether Magnet-shroom can pull something off it
    "without_metal": None,      # Which zombie that leaves behind, or None for a plain one. "" means that it dies.
    "machine": False,           # Whether E.M.Peach switches it off
    # What does nothing to it: "freeze", "chill", "stun", "poison", "push", "lane", "charm", "shrink" or "bean"
    "immune": [],
    "thing": False,             # Whether it is an object, such as a barrel. It is immune to all of that.
    "counts": True,             # Whether it has to be gone to win the level. Only matters for things.
    "under_lobs": False,        # Whether lobbed shots fly over it if there is something else to hit
    "flying": None,             # "low" is over plants that zombies walk over anyway, "high" is over all but tall plants
    "smash": None,              # Damage of one blow to sturdy plants and zombies, for those that smash plants instead of eating them
    "smash_time": 1.5,          # How long it takes to lift its arms for that. A guess.
    "deaf": False               # Whether the music of Neon Mixtape Tour doesn't change its speed
}

# Like dict(), but refuses equal names. JSON quietly keeps only the last one, so a plant that was added twice
# would lose its first stats without anyone noticing.
def unique_names(pairs):
    data = {}
    for name, value in pairs:
        if name in data:
            raise ValueError(f"{name} is listed twice in the attributes folder")
        data[name] = value
    return data

def read_json(name):
    with open(ATTRIBUTES / f"{name}.json", encoding="utf-8") as file:
        return json.load(file, object_pairs_hook=unique_names)

# Every zombie has a file of its own, so that it can be added or taken away without touching the others. They are in the
# order of the worlds, and by name within a world.
def read_zombies():
    zombies = []
    for world in (SHARED, *LEVEL_WORLDS):
        for path in sorted((ATTRIBUTES / "zombies" / world).glob("*.json")):
            stats = ZOMBIE_DEFAULTS | read_json(f"zombies/{world}/{path.stem}") | {"world": world}
            stats["speed"] = SPEEDS.get(stats["speed"], stats["speed"])
            zombies.append((path.stem, stats))
    return unique_names(zombies)

# The files are only read once, because every training level creates a new Game. What was read is kept as text,
# so that load_attributes gives everyone a copy of their own. Changing that copy can't affect another game.
@lru_cache(maxsize=None)
def attributes_text(name):
    if name == "plants":
        return json.dumps(unique_names(plant for world in WORLDS for plant in read_json(f"plants/{world}").items()))
    if name == "zombies":
        return json.dumps(read_zombies())
    return json.dumps(read_json(name))

# "plants" gives the plants of all worlds together, and "zombies" the zombies
def load_attributes(name):
    return json.loads(attributes_text(name))
