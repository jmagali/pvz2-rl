"""The machine of an Arcade Zombie. While 8-bit music plays, 8-Bit Zombies come out of it, also when nobody pushes it."""
from simulation.pieces import to_ticks

# How often, in seconds, and which ones. Guesses.
EVERY = 6
ZOMBIES, CHANCES = ("eight_bit_zombie", "eight_bit_conehead", "eight_bit_buckethead"), (0.6, 0.3, 0.1)

def act(game, zombie, time):
    if game.jam == "eight_bit" and zombie.x < game.cols:
        zombie.timer += 1
        if zombie.timer >= to_ticks(EVERY):
            zombie.timer = 0
            game.add_zombie(ZOMBIES[int(game.rng.choice(3, p=CHANCES))], zombie.row, max(zombie.x - 0.5, 0.1))
    return True

RULES = {"act": act, "look": lambda game, zombie: int(game.jam == "eight_bit")}
