from simulation.challenges.quick_kills import recent, unmet

NAME = "Be quick!"
ABOUT = "Defeat many zombies within a few seconds."
LOST = "YOU WERE NOT QUICK ENOUGH!"

def status(game):
    zombies, seconds = game.level["quick_kills"]
    return f"{recent(game)}/{zombies} in {seconds} s" if unmet(game) else f"{zombies} in {seconds} s: done"
