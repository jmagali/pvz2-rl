"""Minecarts. In Wild West, some columns have a rail with one minecart. Plants only go into the cart, which can be moved along its
rail together with its plant. See Game.move_cart."""
from simulation.elements.shared import pick
from simulation.pieces import Tile

# How many there are, and in how many real levels. Those with more than 6 are special levels that are full of them.
CARTS = {1: 5, 2: 9, 3: 7, 4: 5, 6: 4}
# How many rows a rail covers. Most in the real levels cover the whole column, but the wiki has no numbers, so this is a guess.
LENGTHS = {5: 6, 4: 1, 3: 2, 2: 1}

def make(rng, level, rows, cols, zombie_types):
    level["minecarts"] = []
    free = [col for col in range(cols) if not any(tile[1] == col for tile in level.get("taken", []))]
    for col in sorted(int(col) for col in rng.choice(free, min(pick(rng, CARTS), len(free)), replace=False)):
        length = min(pick(rng, LENGTHS), rows)
        first = int(rng.integers(rows - length + 1))
        level.setdefault("taken", []).extend([row, col] for row in range(rows))
        level["minecarts"].append({"col": col, "rows": [first, first + length - 1], "cart": first + int(rng.integers(length))})

def start(game):
    for rail in game.level["minecarts"]:
        for row in range(rail["rows"][0], rail["rows"][1] + 1):
            game.tiles[row, rail["col"]] = Tile("cart" if row == rail["cart"] else "rail", row, rail["col"])

RULES = {"make": make, "start": start}
