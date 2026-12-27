"""Special rules of the plants from Big Wave Beach. See plant_rules/__init__.py."""

# On water, and on the sand that the water can reach
def lily_pad_fits(game, row, col):
    return col >= game.cols - game.tide_line and game.is_free(row, col)

def lily_pad_look(game, plant):
    return int(game.grid[plant.row][plant.col] is not None)

RULES = {
    "lilypad": {"fits": lily_pad_fits, "look": lily_pad_look}
}
