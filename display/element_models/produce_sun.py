NAME = "Collect a lot of sun!"
ABOUT = "Collect enough sun before the last zombie is gone."
LOST = "YOU DIDN'T COLLECT ENOUGH SUN!"

def status(game):
    return f"Sun made {min(game.sun_made, game.level['produce_sun'])}/{game.level['produce_sun']}"
