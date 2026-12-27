"""What plant food does to the plants from Neon Mixtape Tour. See plant_food/__init__.py."""
from simulation.plant_food.shared import column, copies, everyone, pick, rain, wait

# Hurts what is close more than what is further away
def big_beat(game, plant, food):
    yield from wait(food["seconds"])
    close = game.zombies_in_area(plant.row, plant.col, 1, 1, 1)
    for zombie in game.zombies_in_area(plant.row, plant.col, 2, 2, 2):
        game.damage(zombie, food["damage"] if zombie in close else food["far_damage"])
    game.damage_obstacles(plant.row, plant.col, 1, 1, 1, food["damage"])
    game.show_area("shockwave", plant.row, plant.col, 2, 2, 2)

# Everything in front of it goes to a row next to this one, and stands still there for a while
def big_stink(game, plant, food):
    rows = [row for row in game.rows_near(plant.row, 1) if row != plant.row]
    for zombie in game.zombies_between(plant.row, plant.col, game.cols):
        if not game.resists(zombie, "lane"):
            game.move_row(zombie, rows[int(game.rng.integers(len(rows)))])
            game.stun(zombie, food["stun_time"])
    game.show("gas", plant.col, plant.row, game.cols - plant.col, 1)

# A new one grows where a giant spore kills a zombie, as usual
def giant_spores(game, plant, food):
    def land(zombie):
        row, col = zombie.row, column(game, zombie)
        game.damage(zombie, food["damage"])
        if zombie.health <= 0 and game.fits(row, col, plant.type):
            game.put(row, col, plant.type)
    return rain(game, plant, pick(game, everyone(game), food["shots"]), land)

RULES = {
    "phatbeet": big_beat,
    "celerystalker": copies,
    "garlic": big_stink,
    "sporeshroom": giant_spores
}
