"""Bug Zombie: a big bug that flies over plants and carries an Adventurer Zombie. It drops them when it dies."""

def died(game, zombie):
    game.add_zombie("basic", zombie.row, zombie.x)

# Butter glues its wings together
def buttered(game, zombie):
    game.damage(zombie, zombie.health)

RULES = {"died": died, "buttered": buttered}
