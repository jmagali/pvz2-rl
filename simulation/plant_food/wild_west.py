"""What plant food does to the plants from Wild West. See plant_food/__init__.py."""
from simulation.pieces import TICK_SECONDS, ZOMBIE_WIDTH, to_ticks
from simulation.plant_food.shared import bombard, copies, everyone, gatling, giant_shot, give_armor, pick, wait

# Both of its heads shoot at the same time: forwards like Peashooter and backwards like Repeater
def both_ways(game, plant, food):
    ahead, behind = gatling(game, plant, food["ahead"]), gatling(game, plant, food["behind"], direction=-1)
    streams = [ahead, behind]
    while streams:
        streams = [stream for stream in streams if next(stream, "over") != "over"]
        yield

def big_peas(game, plant, food):
    for _ in range(food["shots"]):
        giant_shot(game, plant, food["damage"])
        yield from wait(food["seconds"] / food["shots"])

# Hangs over one random zombie after another, and hurts it until it is gone
def storm_cloud(game, food):
    target = None
    for i in range(to_ticks(food["seconds"])):
        if target not in game.zombies or target.health <= 0 or target.charmed:
            target = next(iter(pick(game, everyone(game), 1)), None)
        if target is not None:
            game.damage(target, food["damage_per_second"] * TICK_SECONDS)
            if i % 3 == 0:
                x = target.x + ZOMBIE_WIDTH / 2
                game.show("storm_cloud", x - 0.5, target.row - 0.35, 1, 1, 0.3)
        yield

# The cloud doesn't need the plant anymore
def make_cloud(game, plant, food):
    game.let_run(storm_cloud(game, food))

def frozen_melons(game, plant, food):
    return bombard(game, plant, food, lambda zombie: game.chill(zombie, food["chill_time"]))

RULES = {
    "splitpea": both_ways,
    "chilibean": copies,
    "peapod": big_peas,
    "lightningreed": make_cloud,
    "melonpult": bombard,
    "tallnut": give_armor,
    "wintermelon": frozen_melons
}
