"""Bug Zombie: a big bug that flies over plants and carries a Buckethead Adventurer Zombie. It drops them when it dies."""

def died(game, zombie):
    game.add_zombie("buckethead", zombie.row, zombie.x)

# Butter glues its wings together
def buttered(game, zombie):
    game.damage(zombie, zombie.health)

RULES = {"died": died, "buttered": buttered}
