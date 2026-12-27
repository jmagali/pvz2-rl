"""Balloon Zombie: flies over plants until the balloon pops."""
# How much health he has without the balloon
BODY = 250

def act(game, zombie, time):
    if zombie.flying and zombie.health <= BODY:
        zombie.flying = None
    return False

RULES = {"act": act, "look": lambda game, zombie: int(not zombie.flying)}
