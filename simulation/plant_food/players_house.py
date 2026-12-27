"""What plant food does to the plants from Player's House. See plant_food/__init__.py."""
from simulation.plant_food.shared import armed_copies, bombard, gatling, give_armor, give_sun

RULES = {
    "peashooter": gatling,
    "sunflower": give_sun,
    "wallnut": give_armor,
    "potatomine": armed_copies,
    "cabbagepult": bombard
}
