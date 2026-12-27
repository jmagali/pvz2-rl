from simulation.challenges.spend_limit import left

NAME = "Save your sun!"
ABOUT = "Only so much sun can be spent."

def status(game):
    return f"Sun to spend {left(game)}"
