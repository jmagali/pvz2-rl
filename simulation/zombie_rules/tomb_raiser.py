"""Tomb Raiser Zombie: throws bones, and a grave rises where they land."""
from simulation.levels import GRAVE_COLUMNS
from simulation.pieces import Grave, to_ticks
from simulation.zombie_rules.shared import is_due

BONES = 2
# How many graves each of them makes at most
MOST_GRAVES = 6
# The first bone goes to this column of his own row, counted from 0
FIRST_COL = 6
# How long he waits before the first throw, and between throws, in seconds. Guesses.
FIRST_THROW = 3
THROW_TIME = 8

def spawned(game, zombie):
    zombie.timer = to_ticks(FIRST_THROW)

def act(game, zombie, time):
    if not is_due(zombie) or zombie.stage >= MOST_GRAVES or zombie.eating:
        return False
    zombie.timer = to_ticks(THROW_TIME)
    for _ in range(BONES):
        free = [
            (row, col) for row in range(game.rows) for col in range(max(game.cols - GRAVE_COLUMNS, 0), game.cols) if game.is_free(row, col)
        ]
        if not free or zombie.stage >= MOST_GRAVES:
            break
        row, col = (zombie.row, FIRST_COL) if zombie.stage == 0 and (zombie.row, FIRST_COL) in free else free[int(game.rng.integers(len(free)))]
        zombie.stage += 1
        game.graves[row, col] = Grave(row, col, born=game.ticks)
        game.show("bone", zombie.x + 0.2, zombie.row + 0.5, col + 0.3 - zombie.x, row - zombie.row, 0.6)
    return False

RULES = {"spawned": spawned, "act": act}
