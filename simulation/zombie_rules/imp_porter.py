"""Imp Porter: sets up a tent that more zombies come out of. If he dies before that, his backpack falls on a plant."""
from simulation.pieces import to_ticks

# In the real game he does that on gold tiles, which our game only has from Gold Leaf. So he also does it when he gets this far
# (in cells from the house). This and the time he needs, in seconds, are guesses.
CAMP = 6
BUILD_TIME = 2

# "stage" is 1 while he builds, and 2 once he has no backpack anymore
def act(game, zombie, time):
    if zombie.stage == 2 or not 0 <= zombie.x < game.cols:
        return False
    row, col = zombie.row, int(zombie.x)
    if zombie.stage == 0 and game.grid[row][col] is None and (zombie.x <= CAMP or game.has_patch("gold", row, col)):
        zombie.stage, zombie.timer = 1, to_ticks(BUILD_TIME)
    if zombie.stage != 1:
        return False
    zombie.eating = False
    zombie.timer -= 1
    if zombie.timer <= 0:
        game.add_zombie("tent", row, col + 0.2)
        # Without his backpack he is an ordinary imp
        zombie.stage = 2
        zombie.health = min(zombie.health, 190)
    return True

def died(game, zombie):
    col = int(zombie.x)
    if zombie.stage == 2 or not 0 <= col < game.cols:
        return
    plant = game.grid[zombie.row][col]
    if plant is not None:
        game.crush(plant)
    game.add_zombie("backpack", zombie.row, col + 0.2)

RULES = {"act": act, "died": died, "look": lambda game, zombie: int(zombie.stage == 2)}
