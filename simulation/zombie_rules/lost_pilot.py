"""Lost Pilot Zombie: comes down on a parachute somewhere between the fourth and the eighth column, and hangs there for a while."""
from simulation.pieces import to_ticks

COLUMNS = 3, 7
FALL_TIME = 1.5
# How long he hangs above the ground, in seconds. The wiki only says "a while", so it is a guess.
HANG_TIME = 5

# Each one of a group picks a row of his own
def spawned(game, zombie):
    game.move_row(zombie, int(game.rng.integers(game.rows)))
    zombie.x = int(game.rng.integers(COLUMNS[0], COLUMNS[1] + 1)) + 0.3
    zombie.flying = "high"
    zombie.timer = to_ticks(HANG_TIME)
    game.throw(zombie, zombie.row, zombie.x, FALL_TIME, height=0, over_tall=True)

def act(game, zombie, time):
    if zombie.timer:
        zombie.timer -= 1
        if zombie.timer == 0:
            zombie.flying = None
        return True
    return False

RULES = {"spawned": spawned, "act": act, "look": lambda game, zombie: int(zombie.timer == 0)}
