"""Disco-tron 3000: dances, and then four Disco Jetpack Zombies appear around it."""
from simulation.pieces import to_ticks

FIRST_TIME = 6
DANCE_TIME = 5
EVERY = 15
AROUND = ((-1, 0), (1, 0), (0, -1.2), (0, 1.2))

# Its timer counts down to the next time they appear, and it dances during the last part of that
def spawned(game, zombie):
    zombie.timer = to_ticks(FIRST_TIME + DANCE_TIME)

def is_dancing(game, zombie):
    return zombie.timer <= to_ticks(DANCE_TIME)

def act(game, zombie, time):
    zombie.timer -= 1
    if not is_dancing(game, zombie):
        return False
    zombie.eating = False
    if zombie.timer <= 0:
        zombie.timer = to_ticks(EVERY)
        for row, x in AROUND:
            game.add_zombie("disco_jetpack", zombie.row + row, min(max(zombie.x + x, 0.5), game.cols))
    return True

RULES = {"spawned": spawned, "act": act, "look": lambda game, zombie: int(is_dancing(game, zombie))}
