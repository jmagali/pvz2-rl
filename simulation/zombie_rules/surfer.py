"""Surfer Zombie: surfs past the plants in the water. On land he carries his board, and slams it onto the first plant."""
from simulation.attributes import SPEEDS

# How much of his health is the board
BOARD = 700

# "stage" is 0 while he has the board, and 1 without it
def has_board(game, zombie):
    return zombie.stage == 0 and zombie.health > game.zombie_types[zombie.name]["max_health"] - BOARD

def act(game, zombie, time):
    surfs = has_board(game, zombie) and game.is_wet(int(min(zombie.x, game.cols - 1)))
    zombie.pace = SPEEDS["flighty"] if surfs else None
    zombie.flying = "high" if surfs else None
    return False

def meets(game, zombie, plant, time):
    if not has_board(game, zombie) or not game.is_in_the_way(zombie, plant):
        return False
    body = game.zombie_types[zombie.name]["max_health"] - BOARD
    game.crush(plant)
    game.show("shockwave", plant.col, plant.row, 1, 1, 0.3)
    board = game.add_zombie("surfboard", plant.row, plant.col + 0.2)
    if board:
        board.health = zombie.health - body
    zombie.stage, zombie.health = 1, body
    return True

RULES = {"act": act, "meets": meets, "look": lambda game, zombie: 2 if zombie.pace else int(not has_board(game, zombie))}
