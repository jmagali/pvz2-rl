"""What several kinds of special levels do."""
from simulation.attributes import LEVEL_WORLDS, load_attributes

# One of the real levels of this world from a file in attributes/challenges. A world without any gets one of another world, but not
# of Big Wave Beach, because those need water.
def real_level(rng, name, world):
    worlds = load_attributes(f"challenges/{name}")
    levels = worlds.get(world) or [level for other in LEVEL_WORLDS if other != "big_wave_beach" for level in worlds.get(other, [])]
    return levels[int(rng.integers(len(levels)))]
