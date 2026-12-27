"""What plants do that their stats in attributes/plants can't describe.

Each world has a module with RULES = {plant name: {moment: function}}. game.py calls the functions at these moments:

    placed(game, plant, before)      It was just planted. "before" is the plant that stood there, or None.
    act(game, plant)                 Every tick while its timer is 0. It has to set the timer itself.
    shot(game, plant, projectile)    It just shot this projectile, which can still be changed.
    fly(game, projectile)            Moves its projectiles instead of game.py. Returns whether it is still flying.
    hit(game, projectile, zombie)    Its projectile hurt this zombie, directly or with its splash.
    stepped_on(game, plant, zombie)  A zombie is on its tile. Returns True if the zombie does nothing else in this tick.
    blocks(game, plant, zombie)      Returns whether the zombie stops to eat it. Without this, blocks_zombies decides.
    bitten(game, plant, zombie)      Every tick while this zombie eats it.
    eaten(game, plant, zombie)       This zombie just finished eating it.
    makes(game, plant)               Returns how much sun it makes now. Without this, it is sun_amount.
    fits(game, row, col)             Returns whether it can be planted there. Without this, every free tile will do.
    lies(game, patch)                Every tick for what it left on the ground, such as lava. See Game.cover.
    aimed(game, plant, row, col)     A person clicked it and then this tile, for plants that can be fired at any tile.
    look(game, plant)                Returns which version of its drawing to show. Only the window asks for this.

The functions use the methods of Game without an underscore, such as game.damage or game.shoot. They must not import
game.py, because game.py imports them. Units and small classes come from pieces.py.

Graves and the ice around frozen plants are not zombies. A rule that decides by itself when to attack can use
game.has_target to also go for those, and game.damage_obstacles to hurt the ones in an area. Projectiles hit them without
a rule, and "hit" is only called for zombies.

Nothing is called for a plant in ice. A rule that looks at other plants has to ask game.is_frozen about them.
"""
from simulation.plant_rules import (
    ancient_egypt, big_wave_beach, dark_ages, far_future, frostbite_caves, gem_plants, jurassic_marsh, lost_city,
    modern_day, neon_mixtape_tour, pirate_seas, players_house, wild_west
)

MOMENTS = (
    "placed", "act", "shot", "fly", "hit", "stepped_on", "blocks", "bitten", "eaten", "makes", "fits", "lies", "aimed", "look"
)

RULES = {}
for world in (
    players_house, ancient_egypt, pirate_seas, wild_west, far_future, dark_ages, big_wave_beach, frostbite_caves,
    lost_city, neon_mixtape_tour, jurassic_marsh, modern_day, gem_plants
):
    for name, rules in world.RULES.items():
        # A typing mistake would otherwise go unnoticed, because the rule would simply never be used
        if name in RULES or not set(rules) <= set(MOMENTS):
            raise ValueError(f"The rules of {name} in {world.__name__} are double or have an unknown moment")
        RULES[name] = rules
