"""Makes up random levels, so that training does not repeat the same one."""

# Zombie health that spawns per second, on average, in the easiest and hardest levels. level_1 is about 28.
# With 8 plants and lawn mowers, an untrained model wins about 10% of these levels and a simple scripted player 93%.
EASIEST, HARDEST = 20, 180
# Sun at the start of every level, the same as in level_1
STARTING_SUN = 50
# The first zombie always arrives between these times, in seconds
FIRST_ZOMBIE = 20, 35
# A zombie type can only appear once the level has lasted long enough to prepare for it:
# this much health per second, so coneheads come after about 1 minute and bucketheads after about 2.
HEALTH_PER_SECOND = 10
# Share of the zombies that arrive together in the last seconds of the level
FINAL_WAVE_SHARE = 0.3
FINAL_WAVE_SECONDS = 10

# Returns a level in the same format as levels.json. The same rng state always gives the same level.
def random_level(rng, zombie_types):
    first = rng.uniform(*FIRST_ZOMBIE)
    length = rng.uniform(90, 240)
    health_left = length * rng.uniform(EASIEST, HARDEST)
    
    spawns = []
    while health_left > 0:
        if not spawns:
            time = first
        elif rng.random() < FINAL_WAVE_SHARE:
            time = rng.uniform(length - FINAL_WAVE_SECONDS, length)
        else:
            # The square root makes zombies more frequent as the level goes on
            time = first + (length - first) * rng.random() ** 0.5
        
        # The weakest zombie can always appear
        weakest = min(zombie_types, key=lambda name: zombie_types[name]["max_health"])
        names = [name for name, stats in zombie_types.items() if name == weakest or stats["max_health"] <= time * HEALTH_PER_SECOND]
        name = names[int(rng.integers(len(names)))]
        spawns.append({"time": round(time, 1), "zombie": name})
        health_left -= zombie_types[name]["max_health"]
    
    return {
        "starting_sun": STARTING_SUN,
        "sky_sun_amount": 50,
        "sky_sun_interval": round(rng.uniform(7, 12), 1),
        "spawns": spawns
    }
