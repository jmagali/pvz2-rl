"""What plant food does to each plant.

Each world has a file with RULES = {plant name: function(game, plant, food)}, which is found by itself. "food" has the numbers
from "plant_food" in the plant's stats. A plant without a function here can't be fed, such as Cherry Bomb.

An effect that takes a while is a generator: it runs until its next "yield" in every tick. The plant does nothing else until
it is over, and nothing can hurt it. An effect that is over at once just does its work, and returns nothing. Use game.let_run
for something that goes on without the plant, such as the cloud of Lightning Reed.

The plant is healed when it is fed, and again at the end. Like the rules in plant_rules, these use the methods of Game without
an underscore, and don't import game.py. What several plants do is in shared.py.
"""
from importlib import import_module
from pathlib import Path

FOOD_RULES = {}
for path in sorted(Path(__file__).parent.glob("*.py")):
    if path.stem not in ("__init__", "shared"):
        FOOD_RULES |= import_module(f"simulation.plant_food.{path.stem}").RULES
