"""Special rules of the plants from Big Wave Beach. See plant_rules/__init__.py."""

# On water, and on the sand that the water can reach
def lily_pad_fits(game, row, col):
    return col >= game.cols - game.tide_line and game.is_free(row, col)

def lily_pad_look(game, plant):
    return int(game.grid[plant.row][plant.col] is not None)

# Pulls the zombie under water, however strong it is
def tangle_kelp_stepped_on(game, plant, zombie):
    game.damage(zombie, zombie.health)
    game.show("splash", plant.col, plant.row, 1, 1)
    game.lose(plant)
    return True

RULES = {
    "lilypad": {"fits": lily_pad_fits, "look": lily_pad_look},
    "tanglekelp": {"stepped_on": tangle_kelp_stepped_on}
}
