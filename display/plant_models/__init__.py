"""How the plants look, in one file per world with the names from WORLDS in attributes.py.

To add a plant, write a function in the file of its world that draws it on a canvas of 200 x 200, and list it in MODELS
there under its name from attributes/plants. If it shoots something else than a pea, list that in SHOTS as (function,
width in cells, whether it spins as it flies). If it leaves something on the ground, such as lava, list that in GROUND.
The black outline is added afterwards. If the plant can look different, for
example asleep or empty, the function also takes a number that says how. Shapes for several worlds are in shared.py.
"""
from importlib import import_module
from simulation.attributes import WORLDS

# The plants of all worlds together, as {name: function}, and what they shoot
PLANT_MODELS = {}
SHOT_MODELS = {}
# What they leave on the ground, drawn below the plants
GROUND_MODELS = {}
for world in WORLDS:
    for name, draw in import_module(f"display.plant_models.{world}").MODELS.items():
        if name in PLANT_MODELS:
            raise ValueError(f"{name} is drawn twice in plant_models")
        PLANT_MODELS[name] = draw
    SHOT_MODELS |= getattr(import_module(f"display.plant_models.{world}"), "SHOTS", {})
    GROUND_MODELS |= getattr(import_module(f"display.plant_models.{world}"), "GROUND", {})
