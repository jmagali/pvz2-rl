"""Pharaoh Zombie: walks slowly in a sarcophagus that protects him from almost everything, and gets faster without it."""
from simulation.attributes import SPEEDS

# How much health he has without his sarcophagus
BODY = 290
PROTECTED = ("freeze", "chill", "stun", "push", "lane", "bean", "shrink", "charm")

def spawned(game, zombie):
    zombie.immune = PROTECTED

# After any damage, so that the next hit already counts
def act(game, zombie, time):
    if zombie.immune and zombie.health <= BODY:
        zombie.immune = ()
        zombie.pace = SPEEDS["hungry"]
    return False

RULES = {"spawned": spawned, "act": act, "look": lambda game, zombie: int(zombie.health <= BODY)}
