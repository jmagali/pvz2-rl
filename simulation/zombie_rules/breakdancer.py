"""Breakdancer Zombie: while rap plays, he is faster, and kicks other zombies forward."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import is_due

KICK = 1.5
FASTER = 1.5
# How close they have to be, in cells, and how long he waits between kicks, in seconds. Guesses.
REACH = 0.8
KICK_TIME = 2

def act(game, zombie, time):
    raps = game.jam == "rap"
    zombie.pace = game.zombie_types[zombie.name]["speed"] * FASTER if raps else None
    if not is_due(zombie) or not raps:
        return False
    near = [
        other for other in game.in_row[zombie.row]
        if other.name != zombie.name and abs(other.x - zombie.x) <= REACH and other.x > KICK and not other.charmed
        and other.health > 0 and not game.zombie_types[other.name]["thing"] and not other.load
    ]
    if near:
        zombie.timer = to_ticks(KICK_TIME)
        other = min(near, key=lambda other: abs(other.x - zombie.x))
        game.throw(other, zombie.row, other.x - KICK, 0.6, height=0.5)
    return False

RULES = {"act": act}
