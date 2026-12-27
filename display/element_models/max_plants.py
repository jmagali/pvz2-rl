from simulation.challenges.max_plants import left

NAME = "Only a few plants!"
ABOUT = "There can only be a few plants on the lawn at a time."

def status(game):
    most = game.level["max_plants"]
    return f"Plants {most - left(game)}/{most}"
