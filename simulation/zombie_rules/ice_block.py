"""A block of ice that a Troglobite pushes. The Yeti Imp inside gets out when it breaks."""
from simulation.pieces import to_ticks

# How long it stands there once nobody pushes it, before it melts, in seconds. A guess, so that a level always ends.
LEFT_ALONE = 10

def act(game, zombie, time):
    if zombie.owner is None or zombie.owner.health <= 0 or zombie.owner.charmed:
        zombie.timer += 1
        if zombie.timer >= to_ticks(LEFT_ALONE):
            game.damage(zombie, zombie.health)
    return True

RULES = {"act": act, "died": lambda game, zombie: game.add_zombie("yeti_imp", zombie.row, zombie.x)}
