"""Zombie King: stays in the last column and turns the peasants around him into knights."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import has_arrived

STANDS = 8.1
PEASANTS = ("basic", "conehead", "buckethead")
# How often he does that, and how far he reaches, in seconds and cells. Guesses: the wiki only says "slowly" and "nearby".
KNIGHT_TIME = 4
REACH = 4

def meets(game, zombie, plant, time):
    game.crush(plant)
    return True

def act(game, zombie, time):
    if not has_arrived(zombie, STANDS):
        return False
    zombie.eating = False
    others = [other for other in game.zombies if other is not zombie and other.health > 0 and not other.charmed]
    # He gives up when he is the last one
    if not others and game.next_spawn == len(game.spawns):
        game.damage(zombie, zombie.health)
        return True
    zombie.timer += 1
    if zombie.timer < to_ticks(KNIGHT_TIME) or "knight" not in game.zombie_types:
        return True
    peasants = [
        other for other in others
        if other.name in PEASANTS and other.flight is None and not other.stunned and abs(other.x - zombie.x) + abs(other.row - zombie.row) <= REACH
    ]
    if peasants:
        zombie.timer = 0
        peasant = min(peasants, key=lambda other: abs(other.x - zombie.x) + abs(other.row - zombie.row))
        body = game.zombie_types["basic"]["max_health"]
        # The helmet is new, but his body stays as hurt as it was
        game.turn_into(peasant, "knight", game.zombie_types["knight"]["max_health"] - body + min(peasant.health, body))
        game.show("shockwave", peasant.x - 0.2, peasant.row, 1, 1)
    return True

RULES = {"act": act, "meets": meets}
