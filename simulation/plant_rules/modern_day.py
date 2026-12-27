"""Special rules of the plants from Modern Day. See plant_rules/__init__.py."""

# They help each other: every one next to a Moonflower gives it more sun, and a Moonflower gives the others power
SHADOW_PLANTS = ("moonflower", "nightshade", "shadowshroom", "dusklobber", "grimrose")

# How many of the 8 tiles around a plant have one of these plants
def count_around(game, plant, names):
    around = [
        game.grid[row][col] for row in game.rows_near(plant.row, 1)
        for col in range(max(plant.col - 1, 0), min(plant.col + 2, game.cols))
    ]
    return sum(other is not None and other is not plant and game.plant_names[other.type] in names for other in around)

def has_power(game, plant):
    return count_around(game, plant, ("moonflower",)) > 0

def moonflower_makes(game, plant):
    stats = game.plant_types[plant.type]
    return min(stats["sun_amount"] + stats["extra_sun"] * count_around(game, plant, SHADOW_PLANTS), stats["max_sun"])

RULES = {
    "moonflower": {"makes": moonflower_makes}
}
