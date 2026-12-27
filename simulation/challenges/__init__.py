"""What makes a level a special one, such as a limit, an extra goal or a conveyor belt. Every kind has a file of its own, found by
its name. They work in any world, together with the special things of that world.

A level that has it has a key with its name, such as level["flowers"]. The file has RULES = {moment: function}, with the same
moments as in simulation/elements, and these:

    title                               Not a function: what it is called, for the graphs.
    share                               Not a function: in how many of the real levels it is, so that random levels mix them alike.
    excludes                            Not a function: the names of the kinds that it can't be combined with.
    allows(game, plant_type)            Whether this plant can be brought.
    ready(game, plant_type)             Whether this plant can be planted now, apart from its sun and recharge.
    died(game, zombie)                  A zombie died.
    lost(game)                          Returns True once the level is lost.
    unmet(game)                         Returns True as long as its goal is not reached. All zombies gone is a loss then.
    numbers(game)                       Up to NUMBERS numbers from 0 to 1 that the AI sees, such as how much of a limit is left.

"make" can return False when this level can't have it. How it looks is in the file with the same name in display/element_models.
"""
from pathlib import Path
from simulation.elements import load_rules

NUMBERS = 2

CHALLENGES = load_rules(Path(__file__).parent, "simulation.challenges")

# In how many of the random levels there is one. About half of the real levels have one, but most should be normal.
SPECIAL_LEVELS = 0.4
# How many of those have a second one, like 23 of the 177 real ones
SECOND = 0.13

# Gives a level one or two of them, or exactly the one that is asked for
def add_challenges(rng, level, rows, cols, zombie_types, name=None):
    if name is None and rng.random() >= SPECIAL_LEVELS:
        return
    has, wanted = [], 1 if name or rng.random() >= SECOND else 2
    left = dict(CHALLENGES) if name is None else {name: CHALLENGES[name]}
    while left and len(has) < wanted:
        shares = [rules["share"] for rules in left.values()]
        kind = list(left)[int(rng.choice(len(left), p=[share / sum(shares) for share in shares]))]
        rules = left.pop(kind)
        if rules["make"](rng, level, rows, cols, zombie_types) is not False:
            has.append(kind)
            left = {
                other: its for other, its in left.items() if other not in (rules["excludes"] or ()) and kind not in (its["excludes"] or ())
            }
