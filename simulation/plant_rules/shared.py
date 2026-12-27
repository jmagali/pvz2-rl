"""Rules that plants from more than one world use. See plant_rules/__init__.py."""

# For mines: they explode under the first zombie that steps on them, once they are armed
def explode_when_armed(game, plant, zombie):
    if game.is_asleep(plant):
        return False
    game.explode(plant)
    return True
