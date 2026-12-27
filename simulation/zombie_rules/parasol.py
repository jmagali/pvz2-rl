"""Parasol Zombie: lobbed shots bounce off her parasol."""

def struck(game, zombie, projectile):
    return game.plant_types[projectile.type]["lobbed"] and not zombie.frozen and not zombie.stunned

RULES = {"struck": struck}
