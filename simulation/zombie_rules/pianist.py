"""Pianist Zombie: his piano rolls over plants, and its music makes cowboys change their rows."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import roll_over

CRUSH = 6000
DANCERS = ("basic", "conehead", "buckethead", "cart_head")
# How often they change rows, in seconds. The wiki doesn't say it, so it is a guess.
DANCE_TIME = 5

def act(game, zombie, time):
    zombie.timer += 1
    if zombie.timer >= to_ticks(DANCE_TIME):
        zombie.timer = 0
        game.show("music", zombie.x - 0.5, zombie.row, 1.5, 1, 1)
        for dancer in list(game.zombies):
            if dancer.name in DANCERS and dancer.flight is None and not (dancer.frozen or dancer.stunned or dancer.charmed or dancer.rising):
                rows = [row for row in game.rows_near(dancer.row, 1) if row != dancer.row]
                game.move_row(dancer, rows[int(game.rng.integers(len(rows)))])
    return False

def meets(game, zombie, plant, time):
    zombie.eating = False
    # Nothing stops him while the plant is gone in the same moment
    return not roll_over(game, zombie, plant, CRUSH * time)

RULES = {"act": act, "meets": meets}
