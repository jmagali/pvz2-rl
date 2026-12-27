"""Special rules of the plants from Neon Mixtape Tour. See plant_rules/__init__.py."""
from simulation.pieces import to_ticks

# Every fifth beat is a strong one. "count" is the beat that comes next, from 1 to 5.
def phat_beet_act(game, plant):
    stats = game.plant_types[plant.type]
    targets = game.zombies_in_area(plant.row, plant.col, *stats["area"])
    if not targets:
        return
    strong = plant.count == stats["max_count"]
    for zombie in targets:
        game.damage(zombie, stats["strong_damage" if strong else "damage"])
    plant.count = 1 if strong else plant.count + 1
    plant.timer = to_ticks(stats["attack_interval"])
    game.show_area("shockwave", plant.row, plant.col, *stats["area"], seconds=0.6 if strong else 0.3)

RULES = {
    "phatbeet": {"act": phat_beet_act}
}
