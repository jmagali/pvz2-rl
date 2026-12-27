"""Pelican Zombie: flies over low plants. Butter on the bird makes both of them fall."""

def buttered(game, zombie):
    game.damage(zombie, zombie.health)

RULES = {"buttered": buttered}
