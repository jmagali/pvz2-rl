"""The barrel of a Barrel Roller Zombie. Two Imp Pirates jump out when it breaks."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import throw_new

# How long it lies there once nobody pushes it, before it breaks by itself, in seconds. A guess.
LEFT_ALONE = 3

def act(game, zombie, time):
    if zombie.owner is None or zombie.owner.health <= 0 or zombie.owner.charmed:
        zombie.timer += 1
        if zombie.timer >= to_ticks(LEFT_ALONE):
            game.damage(zombie, zombie.health)
    return True

# They go to the rows next to it. At the edge of the lawn, both go to the same one.
def died(game, zombie):
    rows = [row for row in game.rows_near(zombie.row, 1) if row != zombie.row]
    for i in range(2):
        throw_new(game, zombie, "imp_pirate", max(zombie.x - 0.2 * i, 0.1), seconds=0.6, height=0.6, row=rows[i % len(rows)])

RULES = {"act": act, "died": died}
