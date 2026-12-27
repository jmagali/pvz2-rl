"""Imp Porter: sets up a tent that more zombies come out of. If he dies before that, his backpack falls on a plant."""
from simulation.pieces import to_ticks

# He does that on the first gold tile without a plant in his way. The time he needs, in seconds, is a guess.
BUILD_TIME = 2

# "stage" is 1 while he builds, and 2 once he is done
def act(game, zombie, time):
    if zombie.stage == 2 or not 0 <= zombie.x < game.cols:
        return False
    row, col = zombie.row, int(zombie.x)
    if zombie.stage == 0 and game.grid[row][col] is None and game.has_patch("gold", row, col):
        zombie.stage, zombie.timer = 1, to_ticks(BUILD_TIME)
    if zombie.stage != 1:
        return False
    zombie.eating = False
    zombie.timer -= 1
    if zombie.timer <= 0:
        game.add_zombie("tent", row, col + 0.2)
        # The tent is all that is left of him
        zombie.stage = 2
        zombie.health = 0
    return True

def died(game, zombie):
    col = int(zombie.x)
    if zombie.stage == 2 or not 0 <= col < game.cols:
        return
    plant = game.grid[zombie.row][col]
    if plant is not None:
        game.crush(plant)
    game.add_zombie("backpack", zombie.row, col + 0.2)

RULES = {"act": act, "died": died}
