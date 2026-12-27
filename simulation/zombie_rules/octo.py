"""Octo Zombie: throws octopuses on plants, which can't do anything until ours have destroyed the octopus."""
from dataclasses import dataclass
from simulation.pieces import Ice
from simulation.zombie_rules.shared import is_due, random_ticks

FIRST_TIME = 7, 9
THROW_TIME = 11, 14

@dataclass(eq=False)
class Octopus(Ice):
    health: float = 400
    kind: str = "octopus"

def spawned(game, zombie):
    zombie.timer = random_ticks(game, *FIRST_TIME)

# Goes for the closest plant in his row that is still free
def act(game, zombie, time):
    if not is_due(zombie):
        return False
    plant = next((
        plant for plant in reversed(game.grid[zombie.row])
        if plant is not None and plant.col <= zombie.x and not plant.fed and not game.is_frozen(plant) and game.plant_types[plant.type]["blocks_zombies"]
    ), None)
    if plant is not None:
        game.ice[plant.row, plant.col] = Octopus(plant.row, plant.col)
        game.show("octopus_throw", zombie.x + 0.2, zombie.row + 0.3, plant.col + 0.3 - zombie.x, 0.2, 0.5)
        zombie.timer = random_ticks(game, *THROW_TIME)
    return False

RULES = {"spawned": spawned, "act": act}
