"""Super-Fan Imp: explodes at the first plant he touches in the three columns next to the house."""
DAMAGE = 301
COLUMNS = 3

def meets(game, zombie, plant, time):
    if zombie.x >= COLUMNS or not game.is_in_the_way(zombie, plant):
        return False
    game.show("blast", plant.col, plant.row, 1, 1)
    game.hurt_plant(plant, DAMAGE)
    game.damage(zombie, zombie.health)
    return True

RULES = {"meets": meets}
