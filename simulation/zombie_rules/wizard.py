"""Wizard Zombie: turns plants into sheep that do nothing, until he dies."""
from simulation.zombie_rules.shared import is_due, random_ticks

# Until his first spell, and between two of them, in seconds
FIRST_TIME = 7, 9
SPELL_TIME = 11, 14

def spawned(game, zombie):
    zombie.timer = random_ticks(game, *FIRST_TIME)

# Goes for the plant furthest to the right, in his own row and the ones next to it
def act(game, zombie, time):
    if not is_due(zombie):
        return False
    plants = [
        plant for row in game.rows_near(zombie.row, 1) for plant in game.grid[row]
        if plant is not None and not game.is_frozen(plant)
    ]
    if plants:
        most = max(plant.col for plant in plants)
        plants = [plant for plant in plants if plant.col == most]
        plant = plants[int(game.rng.integers(len(plants)))]
        game.enchant(plant, zombie)
        game.show("magic", zombie.x + 0.1, zombie.row + 0.4, plant.col + 0.4 - zombie.x, plant.row - zombie.row, 0.5)
        zombie.timer = random_ticks(game, *SPELL_TIME)
    return False

RULES = {"spawned": spawned, "act": act}
