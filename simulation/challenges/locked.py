"""The plants are given, and sometimes the player can add a few of their own."""
from simulation.challenges.shared import real_level

def make(rng, level, rows, cols, zombie_types):
    level["locked"] = real_level(rng, "locked", level["world"])

def start(game):
    game.fixed = [
        plant for plant in map(game.plant_names.index, game.level["locked"]["plants"]) if game.allows(plant)
    ]
    game.chosen = list(game.fixed)
    game.slots = len(game.chosen) + game.level["locked"]["choice"]

RULES = {"title": "Locked and Loaded", "share": 29, "excludes": ("conveyor", "last_stand"), "make": make, "start": start}
