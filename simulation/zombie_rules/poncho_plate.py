"""A Poncho Zombie who hides a metal grate under his poncho. The poncho falls off after a few hits."""
# How much damage the poncho takes
PONCHO = 60

RULES = {"look": lambda game, zombie: int(game.zombie_types[zombie.name]["max_health"] - zombie.health >= PONCHO)}
