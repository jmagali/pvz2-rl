"""Glitter Zombie: while pop plays, nothing can hurt the zombies behind her, and she skates over plants."""

# How far her rainbow reaches, in tiles
RAINBOW = 3

def act(game, zombie, time):
    if game.plays("pop"):
        for other in game.in_row[zombie.row]:
            if other is not zombie and zombie.x < other.x <= zombie.x + RAINBOW:
                # One tick more than needed, because other zombies may move before her
                other.shielded = 2
        game.show("rainbow", zombie.x + 0.5, zombie.row, RAINBOW, 1, 0.2)
    return False

def meets(game, zombie, plant, time):
    if not game.plays("pop") or not game.is_in_the_way(zombie, plant):
        return False
    game.crush(plant)
    return True

RULES = {"act": act, "meets": meets}
