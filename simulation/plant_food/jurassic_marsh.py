"""What plant food does to the plants from Jurassic Marsh. See plant_food/__init__.py."""
from simulation.plant_food.shared import EVERYONE, armed_copies, giant_shot, give_armor, give_sun, wait

# Rocks that go through all zombies in the row, and push each of them back
def rocks(game, plant, food):
    for _ in range(food["shots"]):
        rock = giant_shot(game, plant, food["damage"])
        rock.targets = EVERYONE
        yield from wait(food["seconds"] / food["shots"])

RULES = {
    "primalpeashooter": rocks,
    "primalwallnut": give_armor,
    "primalsunflower": give_sun,
    "primalpotatomine": armed_copies
}
