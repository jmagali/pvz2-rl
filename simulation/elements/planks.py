"""Planks. In Pirate Seas, the right side of the lawn is water, with a plank over it in some rows. Zombies without a plank only
get across by flying or swinging, and the ones that end up in the water are gone at once."""
from simulation.elements.shared import pick
from simulation.pieces import Tile

# The first five columns are the deck of our ship
DECK = 5
# How many rows have planks, and in how many real levels
ROWS = {2: 14, 3: 6, 4: 9, 5: 2}
# These come in any row. The others walk, so they need a plank. "Imp Cannons only appear on rows without planks" in Day 10.
CROSSERS = "seagull", "swashbuckler", "imp_cannon"
# This one stands on the other ship
STAYS = "imp_cannon"

def make(rng, level, rows, cols, zombie_types):
    planks = sorted(int(row) for row in rng.choice(rows, min(pick(rng, ROWS), rows), replace=False))
    level["planks"] = planks
    for spawn in level["spawns"]:
        if spawn["zombie"] not in CROSSERS:
            # A group keeps sharing a row
            spawn["row"] = planks[spawn["row"] % len(planks)] if "row" in spawn else int(rng.choice(planks))

def start(game):
    for row in range(game.rows):
        for col in range(DECK, game.cols):
            game.tiles[row, col] = Tile("plank" if row in game.level["planks"] else "sea", row, col)

def tick(game):
    for zombie in [*game.zombies, *game.allies]:
        # Its feet are in the middle of its body
        col = int(zombie.x + 0.3)
        if (
            zombie.x >= DECK and zombie.flight is None and not zombie.flying and zombie.name != STAYS and zombie.health > 0
            and game.tile_kind(zombie.row, min(col, game.cols - 1)) == "sea"
        ):
            game.show("splash", min(zombie.x, game.cols - 1), zombie.row, 1, 1)
            game.damage(zombie, zombie.health)
            zombie.health = 0

RULES = {"make": make, "start": start, "tick": tick}
