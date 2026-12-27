"""Special rules of the plants from Dark Ages. See plant_rules/__init__.py."""

# How often it has grown: 0 is small and 2 is as big as it gets
def sun_shroom_size(game, plant):
    age = game.age(plant)
    return sum(age >= time for time in game.plant_types[plant.type]["grow_times"])

def sun_shroom_makes(game, plant):
    stats = game.plant_types[plant.type]
    return (stats["sun_amount"], *stats["grown_sun_amounts"])[sun_shroom_size(game, plant)]

# The zombie that ate it drops sun whenever it is hurt
def sun_bean_eaten(game, plant, zombie):
    stats = game.plant_types[plant.type]
    game.fill_with_sun(zombie, stats["sun_per_damage"], stats["most_sun"])

RULES = {
    "sunshroom": {"makes": sun_shroom_makes, "look": sun_shroom_size},
    "sunbean": {"eaten": sun_bean_eaten}
}
