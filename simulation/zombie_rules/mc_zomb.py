"""MC Zom-B: while rap plays, he swings his microphone and hits all plants around him."""
from simulation.pieces import to_ticks
from simulation.zombie_rules.shared import is_due

HIT = 2001
SWING_TIME = 2

def act(game, zombie, time):
    if not is_due(zombie) or not game.plays("rap") or not 0 <= zombie.x < game.cols:
        return False
    col = int(zombie.x)
    plants = [
        plant for row in game.rows_near(zombie.row, 1) for plant in game.grid[row][max(col - 1, 0):col + 2]
        if plant is not None and game.plant_types[plant.type]["blocks_zombies"]
    ]
    if plants:
        zombie.timer = to_ticks(SWING_TIME)
        game.show_area("shockwave", zombie.row, col, 1, 1, 1, 0.4)
        for plant in plants:
            game.hurt_plant(plant, HIT)
    return False

RULES = {"act": act}
