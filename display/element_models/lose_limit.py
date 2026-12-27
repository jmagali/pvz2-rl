NAME = "Keep your plants!"
ABOUT = "Don't lose too many plants to the zombies."
LOST = "YOU LOST TOO MANY PLANTS!"

def status(game):
    return f"Lost {game.plants_lost}/{game.level['lose_limit']}"
