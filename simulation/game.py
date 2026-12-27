"""The simulated game. It knows nothing about pygame or Gymnasium, so it can run at full speed."""
import math
from simulation.attributes import LEVEL_WORLDS, SPEEDS, load_attributes
from simulation.challenges import CHALLENGES
from simulation.elements import ELEMENTS
from simulation.levels import GRAVE_COLUMNS, random_level
from simulation.pieces import (
    AMBUSH_WARNING, BLAST_SECONDS, CLOSED_TILES, Effect, FROST_STAGES, Field, Flight, FrozenZombie, GRAVE_SUN, Grave, HURRY, ICE_HEALTH, Ice, LIQUIDS, MAX_PLANT_FOOD, MELT_DAMAGE, MOST_SUN, MOWER_SPEED, MOWER_WIDTH, Mower, Patch, Plant, Projectile, RISE_SECONDS, SMALLEST_SUN,
    Obstacle, STORM_SPEED, SUN_FALL, SUN_FLY, SUN_HOP, SUN_POP, Sun, TICK_SECONDS, TICKS_PER_SECOND, WIND_SECONDS, WIND_WARNING, ZOMBIE_WIDTH,
    Zombie, sun_pieces, to_ticks
)
from simulation.plant_food import FOOD_RULES
from simulation.plant_rules import MOMENTS, RULES
from simulation.zombie_rules import ZOMBIE_MOMENTS, ZOMBIE_RULES

# Most plants that can be brought into a level
SEED_SLOTS = 7

# What a plant in attributes/plants does not mention. Times are in seconds, and distances in cells.
# Plants that do something these can't describe have rules in plant_rules.
PLANT_DEFAULTS = {
    # Attacking. "range" is "lane" for shooting along its row, "area" for hurting everything in an area, or None.
    "damage": None, "attack_interval": None, "projectile_speed": None, "range": None,
    "projectiles": 1,       # Fired after each other in one shot
    "max_targets": 1,       # Zombies that one projectile can hit
    "returns": False,       # Whether projectiles fly back, like a boomerang
    "lobbed": False,        # Whether projectiles are thrown in an arc, over anything that is in the way
    "rows_each_side": 0,    # Rows above and below that are shot at too
    "reach": None,          # How many cells ahead it can shoot, or None for the whole row
    "area": None,           # For range "area" and explosions: rows above and below, cells behind, and cells ahead
    "effect": None,         # What is shown when it attacks an area, one of EFFECTS in renderer.py
    "splash_damage": None,  # For zombies in the 3 x 3 cells around the one that was hit
    "thaws": False,         # Whether its fire ends the ice and chill on zombies
    "fire": False,          # Whether it is a fire plant, which cold winds can't freeze
    "warm_interval": None,  # On cold levels: how often it warms the 3 x 3 tiles around it
    "manual": False,        # Whether it only shoots when a person clicks it, or when the AI makes that move.
    "fire_cost": 0,         # How much sun that takes every time
    # Being used up
    "fuse_time": None,      # Explodes once after this time
    "arm_time": None,       # Mines can't explode until this time has passed
    "life_time": None,      # Disappears after this time
    "single_use": False,    # Whether doing its work uses it up, so that it can't be brought back after it was eaten
    # Numbers for the rules in plant_rules
    "butter_chance": 0, "butter_damage": None, "butter_time": None,
    "freeze_time": None,
    "knockback": None, "sleep_time": None,
    # Everything else
    "sun_amount": None, "sun_interval": None,
    "revives": False,       # Whether it brings back eaten plants. The game only remembers those when it was brought along.
    "next_cost": None,      # What the second one costs. After that, each one costs twice as much as the one before.
    "count": 1,             # Heads, leaves or charges it starts with
    "max_count": 1,         # The most it can have
    # "graves", "water", "wind" or "dinosaurs" for plants that can only be brought to levels with those
    "needs": None,
    "swims": False,         # Whether it can stand in water without a Lily Pad
    "on_land": True,        # Whether it can stand on dry tiles
    "on_pad": True,         # Whether it can stand on a Lily Pad or a plank
    "on_ice": False,        # Whether it goes on top of a plant in ice, like Hot Potato
    "on_cart": True,        # Whether it can stand in a minecart
    "carries": False,       # Whether other plants can stand on it, like on a Lily Pad
    "night": False,         # Whether it belongs to the night, like mushrooms
    "blocks_zombies": True,
    "tall": False,          # Whether zombies can't fly, jump or swing over it
    "sturdy": False,        # Whether it survives a blow of a Gargantuar, as long as it has more health than that takes
    "plant_food": None,     # The numbers for what plant food does to it, which is in simulation/plant_food. None is nothing.
    "spiky": 0              # How many barrels or other things that roll over it break before it breaks itself
}

# How far apart the peas of one shot fly, in cells
SHOT_GAP = 0.3

# The plants are chosen before the level starts, and no game time passes until then
CHOOSING = "choosing"
# In a Last Stand, time also stands still while the first plants are planted, until the player sends for the zombies
PLANNING = "planning"
PLAYING = "playing"
WON = "won"
LOST = "lost"

# The level name that makes up a new level for every game. The name of a world does the same, but always in that world, and
# the name of one of CHALLENGES always makes that kind of special level.
RANDOM_LEVEL = "random"

# How the music of Neon Mixtape Tour changes the speed of zombies
JAM_SPEEDS = {"punk": 1.5, "pop": 0.8, "rap": 1, "eight_bit": 1, "metal": 1.25}

class Game:
    # A random level is in the given world, or without one in any of them
    def __init__(self, rows, cols, rng, level="level_1", world=None):
        self.rows = rows
        self.cols = cols
        self.rng = rng
        
        # A plant's number is its position in here
        plants = load_attributes("plants")
        self.plant_names = list(plants)
        self.plant_types = [
            PLANT_DEFAULTS | dict.fromkeys(MOMENTS) | stats | RULES.get(name, {}) | {"feed": FOOD_RULES.get(name)} for name, stats in plants.items()
        ]
        self.zombie_types = {
            name: dict.fromkeys(ZOMBIE_MOMENTS) | stats | ZOMBIE_RULES.get(name, {}) for name, stats in load_attributes("zombies").items()
        }
        
        if level == RANDOM_LEVEL or level in LEVEL_WORLDS or level in CHALLENGES:
            self.level = random_level(
                rng, self.zombie_types, rows, cols, level if level in LEVEL_WORLDS else world, level if level in CHALLENGES else None
            )
        else:
            self.level = load_attributes("levels")[level]
        # Some worlds have slightly different ordinary zombies
        self.world = self.level.get("world")
        if self.world:
            for name, changes in load_attributes("worlds")[self.world].get("zombies", {}).items():
                self.zombie_types[name] |= changes | {"speed": SPEEDS[changes["speed"]] if "speed" in changes else self.zombie_types[name]["speed"]}
        self.spawns = sorted(self.level["spawns"], key=lambda spawn: spawn["time"])
        self.next_spawn = 0
        # In a level without waves, the times at which zombies come count as waves
        self.waves = self.level.get("waves") or [{"time": time, "flag": False} for time in sorted({spawn["time"] for spawn in self.spawns})]
        
        self.ticks = 0
        self.status = CHOOSING
        # Plant numbers, in the order of the seed slots
        self.chosen = []
        # The ones that can't be put back, because the level gives them
        self.fixed = []
        # The plants on the conveyor belt, or None in levels without one
        self.belt = None
        # Plants that must not be lost
        self.endangered = []
        # What special levels count: plants that zombies destroyed, and sun that was spent and collected
        self.plants_lost = self.sun_spent = self.sun_made = 0
        # How many times each plant was planted, by plant number
        self.planted = {}
        self.plant_food = 0
        # What plant food is doing now, as [plant, what still has to happen]. Without a plant, it goes on by itself.
        self.meals = []
        self.slots = min(SEED_SLOTS, len(self.plant_types))
        self.sun = self.level["starting_sun"]
        # The AI gets its sun right away. For a person, it appears on the lawn to be picked up.
        self.auto_collect = True
        self.suns = []
        # The suns the AI got in the latest tick as (amount, x, y), so that the window can show them
        self.new_suns = []
        # Ticks until each plant can be placed again
        self.recharge = [0] * len(self.plant_types)
        self.grid = [[None] * cols for _ in range(rows)]
        # Lily Pads lie below the other plants, so a tile can have both
        self.pads = [[None] * cols for _ in range(rows)]
        # Hot Potatoes lie on top of the plants in ice that they thaw
        self.tops = [[None] * cols for _ in range(rows)]
        self.zombies = []
        # The same zombies for each row, which saves looking through all of them for every plant and projectile
        self.in_row = [[] for _ in range(rows)]
        # The ones that can stop projectiles that aren't aimed at them
        self.covering = []
        # Zombies that changed sides
        self.allies = []
        # Plants that are enchanted or lulled
        self.stuck = []
        self.projectiles = []
        self.effects = []
        # What lies on the tiles, as {(kind, row, column): Patch}
        self.ground = {}
        # The blocks around frozen plants, as {(row, column): Ice}. Also other things that hold a plant, see Ice in pieces.py.
        self.ice = {}
        self.dinosaurs = []
        # The special tiles, as {(row, column): Tile}
        self.tiles = {}
        # As {(row, column): Grave}
        self.graves = {}
        # When more of them will rise
        self.rising_graves = []
        # The force fields, as {column: Field}
        self.fields = {}
        # One for each row. A used mower is None.
        self.mowers = [Mower(row) for row in range(rows)]
        # The special things of the world that this level has, and what else makes it a special level. See the folders elements
        # and challenges.
        self.elements = [rules for name, rules in (ELEMENTS | CHALLENGES).items() if name in self.level]
        for element in self.elements:
            if element["start"]:
                element["start"](self)
        if "graves" in self.level:
            self.add_graves(self.level["graves"]["start"])
            self.rising_graves = sorted(self.level["graves"].get("rising", []), key=lambda rise: rise["time"])
        # The cold winds that have yet to come
        self.winds = sorted(self.level.get("wind", []), key=lambda wind: wind["time"])
        # How many columns from the right are under water now, and how many the water can reach. Most levels have none.
        water = self.level.get("water", {"tides": [0], "tide_line": 0})
        self.tide, self.tide_line = water["tides"][0], water["tide_line"]
        # What the tide still has to change to, as (tick, columns)
        self.next_tides = [(to_ticks(wave["time"]), tide) for wave, tide in zip(self.waves, water["tides"])][1:]
    
    @property
    def seconds(self):
        return self.ticks * TICK_SECONDS
    
    @property
    def plants(self):
        return [plant for row in self.grid for plant in row if plant is not None]
    
    @property
    def lily_pads(self):
        return [pad for row in self.pads for pad in row if pad is not None]
    
    # Everything that stops straight shots
    @property
    def obstacles(self):
        # Checked first, because most levels have neither
        return [*self.graves.values(), *self.ice.values()] if self.graves or self.ice else ()
    
    # The rows that a cold wind is about to hit, which everyone can see
    @property
    def windy_rows(self):
        return {row for wind in self.winds if self.ticks >= to_ticks(wind["time"] - WIND_WARNING) for row in wind["rows"]}
    
    @property
    def hot_potatoes(self):
        # They only exist where there is ice
        return [self.tops[row][col] for row, col in self.ice if self.tops[row][col] is not None] if self.ice else []
    
    # The music that plays in Neon Mixtape Tour, or None
    @property
    def jam(self):
        return next((jam["jam"] for jam in reversed(self.level.get("jams", ())) if self.seconds >= jam["time"]), None)
    
    # Whether zombies that need this music can use their talent. Outside Neon Mixtape Tour they don't need any.
    def plays(self, jam):
        return self.jam == jam or "jams" not in self.level
    
    # The ambush that is being announced, or None
    @property
    def ambush(self):
        return next((
            ambush["kind"] for ambush in self.level.get("ambushes", ()) if ambush["time"] - AMBUSH_WARNING <= self.seconds < ambush["time"]
        ), None)
    
    # How many waves have come so far
    @property
    def waves_come(self):
        return sum(self.ticks >= to_ticks(wave["time"]) for wave in self.waves)
    
    # How far the level is, from 0 to 1. Every wave is an equal part of it, and it is 1 once the last wave comes.
    @property
    def progress(self):
        come = self.waves_come
        if come == len(self.waves):
            return 1.0
        last = to_ticks(self.waves[come - 1]["time"]) if come else 0
        coming = to_ticks(self.waves[come]["time"])
        return (come + (self.ticks - last) / (coming - last)) / len(self.waves)
    
    # Health of every zombie that is still alive or has yet to spawn. The ones that other zombies bring don't count, because
    # nobody knows how many there will be.
    @property
    def zombie_health_left(self):
        waiting = sum(self.zombie_types[spawn["zombie"]]["max_health"] for spawn in self.spawns[self.next_spawn:])
        return waiting + sum(zombie.health for zombie in self.zombies if not zombie.summoned)
    
    # ---- What a player does ----
    
    # Whether the plant can be brought to this level
    def allows(self, plant_type):
        stats = self.plant_types[plant_type]
        # Sunflowers stay at home at night, so that plants like Sun-shroom have to make the sun
        if stats["sun_amount"] and not stats["night"] and "night" in self.level:
            return False
        if any(element["allows"] and not element["allows"](self, plant_type) for element in self.elements):
            return False
        # Some plants need something that only certain levels have, such as graves
        return stats["needs"] is None or stats["needs"] in self.level
    
    # Takes a plant along, or puts it back. Returns whether that was allowed.
    def choose(self, plant_type):
        if self.status != CHOOSING or plant_type in self.fixed:
            return False
        if plant_type in self.chosen:
            self.chosen.remove(plant_type)
        elif len(self.chosen) < self.slots and self.allows(plant_type):
            self.chosen.append(plant_type)
        else:
            return False
        return True
    
    # Starts the level with the chosen plants
    def start(self):
        if self.status != CHOOSING or not self.chosen:
            return False
        self.status = PLANNING if "last_stand" in self.level else PLAYING
        return True
    
    # Ends the planning of a Last Stand. From now on time passes.
    def send_zombies(self):
        if self.status != PLANNING:
            return False
        self.status = PLAYING
        return True
    
    # How much sun the next one of this plant costs
    def cost(self, plant_type):
        stats, before = self.plant_types[plant_type], self.planted.get(plant_type, 0)
        return stats["next_cost"] * 2 ** (before - 1) if stats["next_cost"] and before else stats["sun_cost"]
    
    # Whether the plant was brought along, its seed has recharged and there is enough sun for it. From a conveyor belt, it only
    # has to be there.
    def is_ready(self, plant_type):
        stats = self.plant_types[plant_type]
        if self.belt is not None:
            ready = plant_type in self.belt
        else:
            ready = plant_type in self.chosen and self.recharge[plant_type] == 0 and self.cost(plant_type) <= min(self.sun, MOST_SUN)
        # What is used up at once would be wasted before the zombies come
        if self.status == PLANNING and (stats["fuse_time"] or (stats["placed"] and stats["single_use"])):
            return False
        return ready and not any(element["ready"] and not element["ready"](self, plant_type) for element in self.elements)
    
    # Whether an ordinary plant can stand on this tile
    def is_free(self, row, col):
        if self.grid[row][col] is not None or (row, col) in self.graves or self.tile_kind(row, col) in CLOSED_TILES:
            return False
        return not self.ground or not any(patch.blocks and (patch.row, patch.col) == (row, col) for patch in self.ground.values())
    
    # Which special tile this is, or None
    def tile_kind(self, row, col):
        tile = self.tiles.get((row, col)) if self.tiles else None
        return tile.kind if tile else None
    
    def is_wet(self, col):
        return col >= self.cols - self.tide
    
    # Whether it is in the water itself, without a Lily Pad
    def is_swimming(self, plant):
        return self.is_wet(plant.col) and self.pads[plant.row][plant.col] is None
    
    # Whether this plant can stand on what is there: a Lily Pad, a plank, water or dry ground
    def can_stand(self, row, col, plant_type):
        stats = self.plant_types[plant_type]
        if self.pads[row][col] is not None or self.tile_kind(row, col) == "plank":
            return stats["on_pad"]
        if self.tile_kind(row, col) == "cart":
            return stats["on_cart"]
        return stats["swims"] if self.is_wet(col) else stats["on_land"]
    
    # Whether this plant can go on this tile, apart from its sun and recharge
    def fits(self, row, col, plant_type):
        if (self.tide_line or self.tiles) and not self.can_stand(row, col, plant_type):
            return False
        rule = self.plant_types[plant_type]["fits"]
        return rule(self, row, col) if rule else self.is_free(row, col)

    # The same for every tile at once. The AI asks for this in every step, so it skips what only matters with water
    # or special tiles.
    def tiles_for(self, plant_type):
        rule = self.plant_types[plant_type]["fits"] or Game.is_free
        tiles = [[rule(self, row, col) for col in range(self.cols)] for row in range(self.rows)]
        if self.tide_line or self.tiles:
            tiles = [[free and self.can_stand(row, col, plant_type) for col, free in enumerate(line)] for row, line in enumerate(tiles)]
        return tiles

    def can_place(self, row, col, plant_type):
        return self.status in (PLAYING, PLANNING) and self.is_ready(plant_type) and self.fits(row, col, plant_type)
    
    # Returns whether the plant was placed
    def place(self, row, col, plant_type):
        if not self.can_place(row, col, plant_type):
            return False
        
        stats = self.plant_types[plant_type]
        if self.belt is not None:
            self.belt.remove(plant_type)
        else:
            cost = self.cost(plant_type)
            self.sun -= cost
            self.sun_spent += cost
            if self.status != PLANNING:
                self.recharge[plant_type] = to_ticks(stats["seed_recharge_time"])
        self.planted[plant_type] = self.planted.get(plant_type, 0) + 1
        before = self.grid[row][col]
        plant = self.put(row, col, plant_type)
        if stats["placed"]:
            self._sort_zombies()
            stats["placed"](self, plant, before)
        for element in self.elements:
            if element["placed"]:
                element["placed"](self, plant)
        return True
    
    # Returns whether there was a plant to remove. The one on top goes first, and a Lily Pad last. Its sun only comes back
    # during the planning of a Last Stand.
    def remove(self, row, col):
        plant = self.tops[row][col] or self.grid[row][col] or self.pads[row][col]
        if self.status not in (PLAYING, PLANNING) or plant is None or plant in self.endangered:
            return False
        
        if self.status == PLANNING:
            self.sun += self.plant_types[plant.type]["sun_cost"]
            self.sun_spent -= self.plant_types[plant.type]["sun_cost"]
        self.lose(plant)
        return True
    
    # Picks up a sun from the lawn. It counts right away, and then flies to the counter.
    def collect(self, sun):
        if self.status != PLAYING or sun.flying is not None:
            return False
        self.sun += sun.amount
        self.sun_made += sun.amount
        sun.flying = to_ticks(SUN_FLY)
        return True

    # Whether a plant that waits for a click stands here, is loaded and has enough sun for its shot
    def can_fire(self, row, col):
        plant = self.grid[row][col]
        if self.status != PLAYING or plant is None or plant.timer > 0 or self.is_frozen(plant):
            return False
        stats = self.plant_types[plant.type]
        # A shot counts for the limit of a special level too
        left = min(self.sun, self.level.get("spend_limit", math.inf) - self.sun_spent)
        return stats["manual"] and stats["fire_cost"] <= left
    
    # Shoots with it. Some also need a target, as (row, column). Returns whether that was possible.
    def fire(self, row, col, target=None):
        if not self.can_fire(row, col):
            return False
        plant = self.grid[row][col]
        stats = self.plant_types[plant.type]
        if stats["aimed"] and target is None:
            return False
        self._sort_zombies()
        if stats["aimed"]:
            stats["aimed"](self, plant, *target)
        else:
            self.shoot(plant, row, col + 0.5)
        self.sun -= stats["fire_cost"]
        self.sun_spent += stats["fire_cost"]
        plant.timer = to_ticks(stats["attack_interval"])
        return True
    
    # The plants on this tile that plant food would do something to. On a Lily Pad, that can be two.
    def hungry(self, row, col):
        return [
            plant for plant in (self.grid[row][col], self.pads[row][col])
            if plant is not None and self.plant_types[plant.type]["feed"] and not plant.fed and not self.is_frozen(plant)
        ]
    
    def can_feed(self, row, col):
        return self.status == PLAYING and self.plant_food > 0 and bool(self.hungry(row, col))
    
    # Gives plant food to what stands there. Returns whether that was possible.
    def feed(self, row, col):
        if not self.can_feed(row, col):
            return False
        self.plant_food -= 1
        for plant in self.hungry(row, col):
            self.give_food(plant)
            for element in self.elements:
                if element["fed"]:
                    element["fed"](self, plant)
        return True
    
    # Whether a minecart can go to this tile, which has to be on its rail
    def can_move_cart(self, row, col):
        return self.status == PLAYING and self.tile_kind(row, col) == "rail"
    
    # Moves the minecart of this rail here, together with its plant and what holds that. Returns whether that was possible.
    def move_cart(self, row, col):
        if not self.can_move_cart(row, col):
            return False
        # A column never has two rails
        cart = next(tile for tile in self.tiles.values() if tile.col == col and tile.kind == "cart")
        plant, block, top = self.grid[cart.row][col], self.ice.pop((cart.row, col), None), self.tops[cart.row][col]
        self.grid[cart.row][col] = self.tops[cart.row][col] = None
        self.grid[row][col], self.tops[row][col] = plant, top
        for piece in (plant, block, top):
            if piece is not None:
                piece.row = row
        if block is not None:
            self.ice[row, col] = block
        cart.kind, self.tiles[row, col].kind = "rail", "cart"
        return True
    
    # Sends off the mower in this row. Returns whether there was one waiting.
    def release_mower(self, row):
        mower = self.mowers[row]
        if self.status != PLAYING or mower is None or mower.moving:
            return False
        mower.moving = True
        return True
    
    # ---- Plants ----
    
    # Puts a new plant on a tile, without asking for sun
    def put(self, row, col, plant_type):
        stats = self.plant_types[plant_type]
        # Shooters are ready immediately. Sun producers, bombs and mines have to wait first.
        timer = to_ticks(stats["sun_interval"] or stats["fuse_time"] or stats["arm_time"] or 0)
        plant = Plant(plant_type, row, col, stats["max_health"], timer, stats["max_health"], self.ticks, stats["count"])
        if stats["carries"]:
            self.pads[row][col] = plant
            return plant
        if stats["on_ice"]:
            self.tops[row][col] = plant
            return plant
        self.grid[row][col] = plant
        # The plant that fell here can't come back anymore
        if self.ground and not stats["revives"]:
            self.ground.pop(("fallen", row, col), None)
        return plant
    
    # Starts what plant food does to a plant, and heals it
    def give_food(self, plant):
        stats = self.plant_types[plant.type]
        plant.health = plant.max_health
        self.show("fed", plant.col, plant.row, 1, 1, 1)
        meal = stats["feed"](self, plant, stats["plant_food"])
        # Some effects are over at once
        if meal is not None:
            plant.fed = True
            self.meals.append([plant, meal])
    
    # Lets something go on by itself, also when the plant it came from is gone. It is a generator, which runs until its next
    # "yield" in every tick.
    def let_run(self, meal):
        self.meals.append([None, meal])
    
    def _update_meals(self):
        going = []
        # What starts during this comes after it in the list, and also begins in this tick
        for plant, meal in self.meals:
            gone = plant is not None and not any(layer[plant.row][plant.col] is plant for layer in (self.grid, self.pads))
            if not gone and next(meal, "over") != "over":
                going.append([plant, meal])
            elif plant is not None:
                plant.fed, plant.health = False, plant.max_health
        self.meals = going
    
    # Puts copies of a plant on random free tiles, at most this many
    def add_copies(self, plant, number):
        free = [(row, col) for row, line in enumerate(self.tiles_for(plant.type)) for col, fits in enumerate(line) if fits]
        chosen = self.rng.choice(len(free), min(number, len(free)), replace=False) if free else []
        return [self.put(*free[i], plant.type) for i in chosen]
    
    # Takes away a plant that was eaten or used up
    def lose(self, plant):
        if self.tops[plant.row][plant.col] is plant:
            self.tops[plant.row][plant.col] = None
            return
        for layer in (self.grid, self.pads):
            if layer[plant.row][plant.col] is plant:
                layer[plant.row][plant.col] = None
                # Its ice goes with it
                if self.ice:
                    self.ice.pop((plant.row, plant.col), None)
    
    # Covers a tile with something from GROUND, for some seconds or for good. Sap and lava don't last in water.
    def cover(self, kind, row, col, plant_type, seconds=None, blocks=False):
        patch = Patch(kind, row, col, plant_type, None if seconds is None else to_ticks(seconds), blocks)
        if kind not in LIQUIDS or not self.is_wet(col):
            self.ground[kind, row, col] = patch
        return patch
    
    def has_patch(self, kind, row, col):
        return (kind, row, col) in self.ground
    
    # How long ago it was planted, in seconds
    def age(self, plant):
        return (self.ticks - plant.born) * TICK_SECONDS
    
    # Whether it can't do its work yet, such as a mine that isn't armed
    def is_asleep(self, plant):
        stats = self.plant_types[plant.type]
        return plant.timer > 0 and bool(stats["sleep_time"] or stats["arm_time"])
    
    # Whether it is stuck in a block of ice or under a spell, and can't do anything
    def is_frozen(self, plant):
        return (plant.row, plant.col) in self.ice or plant in self.stuck
    
    # Turns a plant into a sheep until this zombie is gone
    def enchant(self, plant, zombie):
        if plant.fed:
            return
        plant.enchanted = zombie
        if plant not in self.stuck:
            self.stuck.append(plant)
    
    # Lets a plant do nothing for a while. A second time only makes it last as long as the longer one.
    def lull(self, plant, seconds):
        if plant.fed:
            return
        plant.lulled = max(plant.lulled, to_ticks(seconds))
        if plant not in self.stuck:
            self.stuck.append(plant)
    
    def _update_stuck(self):
        for plant in self.stuck:
            plant.lulled = max(plant.lulled - 1, 0)
            # Mowers and other zombies can also end it
            if plant.enchanted and (plant.enchanted.health <= 0 or plant.enchanted.charmed):
                plant.enchanted = None
        self.stuck = [
            plant for plant in self.stuck
            if (plant.lulled or plant.enchanted) and any(layer[plant.row][plant.col] is plant for layer in (self.grid, self.pads))
        ]
    
    # Moves a plant to a free tile. What holds it stays behind, and so does a Lily Pad.
    def move_plant(self, plant, row, col):
        self.grid[plant.row][plant.col] = None
        self.ice.pop((plant.row, plant.col), None)
        self.tops[plant.row][plant.col] = None
        plant.row, plant.col = row, col
        self.grid[row][col] = plant
    
    # A zombie destroys a plant without eating it. The one in water without anything on it can be a Lily Pad.
    def crush(self, plant):
        if plant.fed or not any(layer[plant.row][plant.col] is plant for layer in (self.grid, self.pads, self.tops)):
            return
        self.lose(plant)
        self.plants_lost += 1
        if not self.plant_types[plant.type]["single_use"] and any(self.plant_types[chosen]["revives"] for chosen in self.chosen):
            self.cover("fallen", plant.row, plant.col, plant.type)
    
    # A zombie hurts a plant without eating it. What holds the plant takes the damage first. Returns whether the plant is gone.
    def hurt_plant(self, plant, amount):
        block = self.ice.get((plant.row, plant.col)) if self.ice else None
        if block is not None and self.tops[plant.row][plant.col] is not plant:
            self.damage_obstacle(block, amount)
            return False
        self._wear(plant, amount)
        if plant.health > 0:
            return False
        self.crush(plant)
        return True
    
    # Armor from plant food takes the damage first
    def _wear(self, plant, amount):
        if not plant.fed:
            stopped = min(plant.armor, amount)
            plant.armor -= stopped
            plant.health -= amount - stopped
    
    # The closest plant that is so tall that zombies can't get over it, on the way from x to the left as far as "end"
    def tall_plant(self, row, x, end):
        for col in range(min(int(x), self.cols - 1), max(int(end), 0) - 1, -1):
            plant = self.grid[row][col]
            if plant is not None and self.plant_types[plant.type]["tall"]:
                return plant
        return None
    
    # How much sun it makes at a time
    def sun_from(self, plant):
        stats = self.plant_types[plant.type]
        return stats["makes"](self, plant) if stats["makes"] else stats["sun_amount"]
    
    # Which version of its drawing it shows, where 0 is the normal one. Only the window asks for this.
    def look(self, plant):
        stats = self.plant_types[plant.type]
        if stats["look"]:
            return stats["look"](self, plant)
        return int(self.is_asleep(plant) or (stats["manual"] and plant.timer > 0))
    
    # Gives sun from this position. A person has to pick it up from the lawn.
    def make_sun(self, amount, x, y):
        if self.auto_collect:
            self.sun += amount
            self.sun_made += amount
            self.new_suns.append((amount, x, y))
            return
        for i, piece in enumerate(sun_pieces(amount)):
            self.suns.append(Sun(piece, (x, y), (x + 0.25 - i * 0.5, y + 0.35), to_ticks(SUN_POP), SUN_HOP))
    
    # ---- Force fields ----
    
    # Puts one up on the right edge of this column, in all rows. A new one takes the place of an old one.
    def add_field(self, col, health, blows):
        self.fields[col] = Field(health, health, health / blows)
    
    # The column of the force field that something at x runs into, or None
    def field_at(self, x):
        return next((col for col in self.fields if col + 0.75 <= x <= col + 1), None)
    
    def hurt_field(self, col, damage):
        self.fields[col].health -= damage
        if self.fields[col].health < 1:
            del self.fields[col]
    
    # ---- Finding zombies ----
    
    # The row itself and the ones around it, without those outside the lawn
    def rows_near(self, row, each_side):
        return range(max(row - each_side, 0), min(row + each_side + 1, self.rows))
    
    # The zombies in a row whose body is at least partly between these two positions
    def zombies_between(self, row, left, right):
        return [
            zombie for zombie in self.in_row[row]
            if zombie.x <= right and zombie.x + ZOMBIE_WIDTH >= left and zombie.health > 0 and not zombie.charmed
        ]
    
    # The zombies around a tile
    def zombies_in_area(self, row, col, rows_each_side, behind, ahead):
        return [
            zombie for near in self.rows_near(row, rows_each_side)
            for zombie in self.zombies_between(near, col - behind, col + 1 + ahead)
        ]
    
    # ---- Graves ----
    
    # Puts up new graves on random free tiles
    def add_graves(self, number):
        free = [
            (row, col) for row in range(self.rows) for col in range(max(self.cols - GRAVE_COLUMNS, 0), self.cols) if self.is_free(row, col)
        ]
        for i in self.rng.choice(len(free), min(number, len(free)), replace=False):
            self.graves[free[i]] = Grave(*free[i], born=self.ticks if self.status == PLAYING else None)
            for element in self.elements:
                if element["grave"]:
                    element["grave"](self, self.graves[free[i]])
    
    # Takes away a grave, which leaves what is in it
    def break_grave(self, grave):
        if self.graves.pop((grave.row, grave.col), None):
            if isinstance(grave, FrozenZombie):
                self.add_zombie(grave.zombie, grave.row, grave.x)
            if grave.gift == "sun":
                self.make_sun(GRAVE_SUN, grave.col + 0.5, grave.row + 0.4)
            elif grave.gift == "food":
                self.gain_food(grave.col, grave.row)
    
    # ---- Graves and ice ----
    
    def obstacles_between(self, row, left, right):
        return [
            obstacle for obstacle in self.obstacles
            if obstacle.row == row and obstacle.x <= right and obstacle.x + ZOMBIE_WIDTH >= left
        ]
    
    # The plant or Lily Pad that a zombie touches with its front edge, or None
    def plant_at(self, row, x):
        if not 0 <= x < self.cols:
            return None
        # Plants can stand on a Lily Pad, and zombies can only reach it while it floats
        return self.grid[row][int(x)] or (self.pads[row][int(x)] if self.is_wet(int(x)) else None)
    
    # Whether there is a zombie, a grave or ice to shoot at in a row, between these two positions
    def has_target(self, row, left, right):
        return bool(self.zombies_between(row, left, right) or self.obstacles_between(row, left, right))
    
    def damage_obstacle(self, obstacle, amount):
        obstacle.health -= amount
        if obstacle.health <= 0:
            if isinstance(obstacle, Grave):
                self.break_grave(obstacle)
            else:
                self.set_free(obstacle)
    
    # Hurts the graves and ice around a tile, except what was hit already. Returns whether there were any.
    def damage_obstacles(self, row, col, rows_each_side, behind, ahead, amount, already_hit=None):
        # Checked first, because most levels have neither
        if not amount or not (self.graves or self.ice):
            return False
        near = [
            obstacle for obstacle in self.obstacles
            if abs(obstacle.row - row) <= rows_each_side and col - behind <= obstacle.col <= col + ahead and obstacle is not already_hit
        ]
        for obstacle in near:
            self.damage_obstacle(obstacle, amount)
        return bool(near)
    
    # ---- Cold ----
    
    # Puts one more stage of frost on every plant in these rows, except fire plants. The last one locks it up in ice.
    def blow(self, rows):
        for row in rows:
            self.show("cold_wind", 0, row, self.cols, 1, WIND_SECONDS)
            for plant in self.grid[row]:
                if plant is not None:
                    self.add_frost(plant)
    
    # Fire plants don't mind, and what is stuck already can't get colder
    def add_frost(self, plant):
        if plant.fed or self.is_frozen(plant) or self.plant_types[plant.type]["fire"]:
            return
        plant.frost += 1
        if plant.frost == FROST_STAGES:
            plant.frost = 0
            self.ice[plant.row, plant.col] = Ice(plant.row, plant.col)
    
    # Heat for the plants around a tile. A pulse takes away one stage of frost, or a part of the ice. An explosion ends all of it.
    def warm(self, row, col, rows_each_side, behind, ahead, explosion=False):
        for block in list(self.graves.values()):
            # An explosion hurts it anyway
            if isinstance(block, FrozenZombie) and not explosion and abs(block.row - row) <= rows_each_side and col - behind <= block.col <= col + ahead:
                self.damage_obstacle(block, MELT_DAMAGE)
        for near in self.rows_near(row, rows_each_side):
            for plant in self.grid[near][max(col - behind, 0):col + ahead + 1]:
                if plant is None:
                    continue
                block = self.ice.get((near, plant.col))
                if block is not None:
                    if block.kind == "ice":
                        self.damage_obstacle(block, ICE_HEALTH if explosion else MELT_DAMAGE)
                elif plant.frost:
                    plant.frost = 0 if explosion else plant.frost - 1
    
    # The plant comes out of its broken ice without any frost. If it makes sun, it gives that right away. A Hot Potato on the
    # ice is used up, also when something else broke the ice first.
    def set_free(self, ice):
        if self.ice.pop((ice.row, ice.col), None):
            self.tops[ice.row][ice.col] = None
            plant = self.grid[ice.row][ice.col]
            if ice.kind == "ice" and self.plant_types[plant.type]["sun_amount"]:
                plant.timer = 0
    
    # ---- Hurting zombies ----
    
    # Whether this does nothing to a zombie, such as "freeze" or "push"
    def resists(self, zombie, kind):
        stats = self.zombie_types[zombie.name]
        return stats["thing"] or zombie.shielded > 0 or kind in stats["immune"] or kind in zombie.immune
    
    # "thaws" is for fire
    def damage(self, zombie, amount, thaws=False):
        if zombie.shielded:
            return
        rule = self.zombie_types[zombie.name]["hurt"]
        if rule:
            amount = rule(self, zombie, amount, thaws)
        if zombie.sun_left > 0:
            self._drop_sun(zombie, min(amount * zombie.weakness, zombie.health))
        zombie.health -= amount * zombie.weakness
        if thaws:
            zombie.frozen = zombie.chilled = 0
    
    # From now on, the zombie drops sun when it is hurt: "rate" for every point of damage, and never more than "most"
    def fill_with_sun(self, zombie, rate, most):
        # A second time changes nothing, because "most" counts for its whole life
        if not zombie.sun_rate:
            zombie.sun_rate, zombie.sun_left = rate, most
    
    def _drop_sun(self, zombie, hurt):
        # Damage to a zombie that is dead already counts for nothing. Rounding hides that 0.2 isn't exact.
        zombie.sun_owed = round(zombie.sun_owed + max(hurt, 0) * zombie.sun_rate, 6)
        amount = min(int(zombie.sun_owed // SMALLEST_SUN) * SMALLEST_SUN, zombie.sun_left)
        if amount:
            zombie.sun_owed -= amount
            zombie.sun_left -= amount
            self.make_sun(amount, zombie.x + ZOMBIE_WIDTH / 2, zombie.row + 0.4)
    
    # Plant food appears here, and is picked up by itself. More than the most is lost.
    def gain_food(self, x, row):
        self.plant_food = min(self.plant_food + 1, MAX_PLANT_FOOD)
        self.show("dropped_food", x, row, 1, 1, 1.5)
    
    # A glowing zombie leaves its plant food
    def _drop_food(self, zombie):
        if zombie.food:
            zombie.food = False
            self.gain_food(zombie.x, zombie.row)
    
    # Ice, which fire can melt
    def freeze(self, zombie, seconds):
        self._cool(zombie)
        # Zombies from the ice age only get slower
        if self.resists(zombie, "freeze"):
            self.chill(zombie, seconds)
            return
        zombie.frozen = max(zombie.frozen, to_ticks(seconds))
        zombie.eating = False
    
    def _cool(self, zombie):
        rule = self.zombie_types[zombie.name]["cooled"]
        if rule and not zombie.shielded:
            rule(self, zombie)
    
    # Butter, gas or a blow
    def stun(self, zombie, seconds, butter=False):
        if self.resists(zombie, "stun"):
            return
        zombie.stunned = max(zombie.stunned, to_ticks(seconds))
        zombie.buttered = butter
        zombie.eating = False
        rule = self.zombie_types[zombie.name]["buttered"]
        if butter and rule:
            rule(self, zombie)
    
    # Half speed because of cold, which fire can end
    def chill(self, zombie, seconds):
        self._cool(zombie)
        if self.resists(zombie, "chill"):
            return
        zombie.chilled = max(zombie.chilled, to_ticks(seconds))
    
    # Half speed for any other reason
    def slow(self, zombie, seconds):
        if self.resists(zombie, "chill"):
            return
        zombie.slowed = max(zombie.slowed, to_ticks(seconds))
    
    # "damage" is per second
    def poison(self, zombie, seconds, damage):
        if self.resists(zombie, "poison"):
            return
        zombie.poisoned = max(zombie.poisoned, to_ticks(seconds))
        zombie.poison = damage
    
    # Not further than the right edge of the lawn
    def push_back(self, zombie, cells):
        if self.resists(zombie, "push"):
            return
        zombie.x = min(zombie.x + cells, float(self.cols))
        zombie.eating = False
    
    # The same, but spread over some seconds in which it can't walk or eat
    def blow_back(self, zombie, cells, seconds):
        if self.resists(zombie, "push"):
            return
        # One tick more, so that the window can still tell in the last one that the wind moved it
        zombie.blown = to_ticks(seconds) + 1
        zombie.wind = cells / seconds
        zombie.eating = False
    
    # Nobody goes into the water between the planks by himself
    def can_walk(self, row, x):
        return self.tile_kind(row, min(int(x + ZOMBIE_WIDTH / 2), self.cols - 1)) != "sea"
    
    # Sends it to one of the rows next to its own, if there is one it can walk on
    def change_lane(self, zombie):
        rows = [row for row in self.rows_near(zombie.row, 1) if row != zombie.row and self.can_walk(row, zombie.x)]
        if rows:
            self.move_row(zombie, rows[int(self.rng.integers(len(rows)))])
    
    def move_row(self, zombie, row):
        if self.resists(zombie, "lane") or not self.can_walk(row, zombie.x):
            return
        if zombie in self.in_row[zombie.row]:
            self.in_row[zombie.row].remove(zombie)
        zombie.row = row
        self.in_row[row].append(zombie)
        zombie.eating = False
    
    # Makes a zombie fight on our side. It joins the allies once all zombies have moved.
    def charm(self, zombie):
        if self.resists(zombie, "charm"):
            return
        self._drop_food(zombie)
        zombie.charmed = True
        zombie.eating = False
        zombie.rising = 0
    
    # ---- What zombies can do ----
    
    # Brings another zombie or thing onto the lawn, and returns it. Without a file for it or outside the lawn, nothing happens.
    def add_zombie(self, name, row, x=None, summoned=True, owner=None):
        if name not in self.zombie_types or not 0 <= row < self.rows:
            return None
        stats = self.zombie_types[name]
        zombie = Zombie(name, row, float(self.cols if x is None else x), stats["max_health"], summoned=summoned, owner=owner)
        zombie.flying = stats["flying"]
        self.zombies.append(zombie)
        self.in_row[row].append(zombie)
        if stats["spawned"]:
            stats["spawned"](self, zombie)
        return zombie
    
    # Throws a zombie through the air, so that it lands at x in this row. Tall plants stop it, unless it flies over everything.
    def throw(self, zombie, row, x, seconds, height=1.0, over_tall=False):
        tall = None if over_tall or x >= zombie.x else self.tall_plant(row, zombie.x, x)
        x = max(x, tall.col + 1.0) if tall else x
        zombie.flight = Flight(max(to_ticks(seconds), 1), max(to_ticks(seconds), 1), (zombie.x, zombie.row), height)
        zombie.row, zombie.x, zombie.eating = row, float(x), False
        self._sort_zombies()
    
    def _fly_on(self, zombie):
        zombie.flight.ticks -= 1
        if zombie.flight.ticks <= 0:
            zombie.flight = None
            zombie.came_from = None
            self._sort_zombies()
            rule = self.zombie_types[zombie.name]["landed"]
            if rule:
                rule(self, zombie)
    
    # Turns it into another zombie that stands in the same place, with the health of that one or as much as is given
    def turn_into(self, zombie, name, health=None):
        if name in self.zombie_types:
            zombie.name, zombie.flying = name, self.zombie_types[name]["flying"]
            zombie.health = self.zombie_types[name]["max_health"] if health is None else health
    
    # How fast it walks now, in cells per second, apart from the cold
    def speed_of(self, zombie):
        stats = self.zombie_types[zombie.name]
        if zombie.storm is not None:
            return STORM_SPEED
        speed = stats["speed"] if zombie.pace is None else zombie.pace
        if "jams" in self.level and not stats["deaf"]:
            speed *= JAM_SPEEDS[self.jam]
        if zombie.hurried and not (zombie.chilled or zombie.slowed):
            speed *= HURRY
        return speed
    
    # Whether it flies over this plant
    def flies_over(self, zombie, plant):
        rules = self.plant_types[plant.type]
        return zombie.flying is not None and not rules["tall"] and (zombie.flying == "high" or not rules["blocks_zombies"])
    
    # What an ordinary zombie does: it eats the plant in front of it, or walks on
    def advance(self, zombie, time):
        stats = self.zombie_types[zombie.name]
        field = self.field_at(zombie.x) if self.fields else None
        if field is not None:
            zombie.eating = True
            zombie.swing += time
            if not stats["smash"]:
                self.hurt_field(field, stats["damage_per_second"] * zombie.bite * time)
            elif zombie.swing >= stats["smash_time"] - TICK_SECONDS / 2:
                zombie.swing = 0
                self.hurt_field(field, self.fields[field].blow)
            return
        plant = self.plant_at(zombie.row, zombie.x)
        if plant is not None and not self.flies_over(zombie, plant):
            block = self.ice.get((plant.row, plant.col)) if self.ice else None
            rules = self.plant_types[plant.type]
            if block is None and not plant.fed and not zombie.flying and rules["stepped_on"] and rules["stepped_on"](self, plant, zombie):
                zombie.eating = False
                return
            if stats["meets"] and stats["meets"](self, zombie, plant, time):
                return
            if stats["smash"]:
                self.smash(zombie, plant, time)
                return
            if self.eat(zombie, plant, time):
                return
        zombie.eating = False
        zombie.x -= self.speed_of(zombie) * time
    
    # What a zombie does that walks to the right. Its front is on its other side then.
    def walk_back(self, zombie, time):
        plant = self.plant_at(zombie.row, zombie.x + ZOMBIE_WIDTH)
        if plant is not None and self.eat(zombie, plant, time):
            return
        zombie.eating = False
        zombie.x += self.speed_of(zombie) * time
        if zombie.x > self.cols:
            # It has left the lawn
            zombie.health = 0
    
    # Whether a zombie has to stop for this plant
    def is_in_the_way(self, zombie, plant):
        rules = self.plant_types[plant.type]
        # What holds a plant is in the way, even around plants that zombies otherwise walk over
        if self.ice and (plant.row, plant.col) in self.ice:
            return True
        return bool(rules["blocks"](self, plant, zombie) if rules["blocks"] else rules["blocks_zombies"])
    
    # Takes a bite out of a plant if it is in the way, and returns whether it was. A Hot Potato on its ice goes first, then the ice.
    def eat(self, zombie, plant, time):
        if not self.is_in_the_way(zombie, plant):
            return False
        bite = self.zombie_types[zombie.name]["damage_per_second"] * zombie.bite * time
        block, potato = self.ice.get((plant.row, plant.col)), self.tops[plant.row][plant.col]
        zombie.eating, zombie.hurried = True, False
        if block is None or potato is not None:
            self._bite(zombie, potato or plant, bite)
        else:
            self.damage_obstacle(block, bite)
        return True
    
    # Lifts its arms and then hits the plant hard, over and over. "swing" counts the time since the last blow.
    def smash(self, zombie, plant, time):
        stats = self.zombie_types[zombie.name]
        zombie.eating = True
        zombie.swing += time
        if zombie.swing >= stats["smash_time"] - TICK_SECONDS / 2:
            zombie.swing = 0
            self.show("shockwave", plant.col, plant.row, 1, 1, 0.3)
            self.pound(plant, stats["smash"] * zombie.bite)
    
    # One blow destroys any plant, apart from a sturdy one and Spikerock. What holds the plant takes it first. Returns whether
    # the plant is gone.
    def pound(self, plant, damage):
        rules = self.plant_types[plant.type]
        if rules["spiky"]:
            damage = plant.max_health / rules["spiky"]
        elif not rules["sturdy"]:
            # Armor holds off one blow
            if plant.armor:
                plant.armor = 0
                return False
            damage = max(damage, plant.health)
        return self.hurt_plant(plant, damage)
    
    # Shoots along a row from x, to the right or with direction -1 to the left. Returns the projectiles, so that rules can
    # still change them.
    def shoot(self, plant, row, x, direction=1, projectiles=None):
        stats = self.plant_types[plant.type]
        over_obstacles = stats["lobbed"]
        if direction > 0:
            ahead = [z for z in self.in_row[row] if z.x + ZOMBIE_WIDTH >= x]
            if over_obstacles:
                # It would rather hit a zombie than what that zombie pushes
                ahead = [z for z in ahead if not self.zombie_types[z.name]["under_lobs"]]
            aim = min((z.x for z in ahead), default=None)
            if aim is None:
                # Without a zombie to throw at, lobbed shots go for the closest grave or ice
                over_obstacles = False
                aim = min((obstacle.x for obstacle in self.obstacles_between(row, x, self.cols)), default=self.cols)
            # Half a cell more, because it is shot from the middle of the plant's own tile
            end = self.cols if stats["reach"] is None else min(x + 0.5 + stats["reach"], self.cols)
        else:
            aim = max((z.x for z in self.in_row[row] if z.x <= x), default=0)
            end = 0 if stats["reach"] is None else max(x - 0.5 - stats["reach"], 0)
        
        shots = []
        for i in range(projectiles or stats["projectiles"]):
            projectile = Projectile(
                plant.type, row, x - direction * i * SHOT_GAP, direction * stats["projectile_speed"], stats["damage"],
                stats["max_targets"], x, aim, end, row + 0.5, returns=stats["returns"], over_obstacles=over_obstacles
            )
            if stats["shot"]:
                stats["shot"](self, plant, projectile)
            shots.append(projectile)
        self.projectiles += shots
        return shots
    
    # Hurts everything in the plant's area and uses the plant up
    def explode(self, plant):
        stats = self.plant_types[plant.type]
        for zombie in self.zombies_in_area(plant.row, plant.col, *stats["area"]):
            self.damage(zombie, stats["damage"], stats["thaws"] or stats["fire"])
        self.damage_obstacles(plant.row, plant.col, *stats["area"], stats["damage"])
        if stats["fire"] and "wind" in self.level:
            self.warm(plant.row, plant.col, *stats["area"], explosion=True)
        self.show_area(stats["effect"] or "blast", plant.row, plant.col, *stats["area"])
        self.lose(plant)
    
    # Shows something for a moment. x and y are the left and top edge.
    def show(self, kind, x, y, width, height, seconds=BLAST_SECONDS):
        self.effects.append(Effect(kind, x, y, width, height, to_ticks(seconds), to_ticks(seconds)))
        return self.effects[-1]
    
    # Shows something over the area of an attack. If that is all in front of the plant, it leaves out the plant's own tile.
    def show_area(self, kind, row, col, rows_each_side, behind, ahead, seconds=BLAST_SECONDS):
        left = col + 1 if ahead and not behind else col - behind
        self.show(kind, left, row - rows_each_side, col + 1 + ahead - left, 1 + 2 * rows_each_side, seconds)
    
    # ---- Time ----
    
    # Moves the game forward by one tick
    def tick(self):
        if self.status != PLAYING:
            return
        
        self.ticks += 1
        self.new_suns = []
        for zombie in self.zombies:
            zombie.came_from = zombie.x
        for ally in self.allies:
            ally.came_from = ally.x
        # Only plants that were brought along can be recharging, and going through all the others takes time
        for plant_type in self.chosen:
            if self.recharge[plant_type] > 0:
                self.recharge[plant_type] -= 1
        
        if self.level["sky_sun_amount"] and self.ticks % to_ticks(self.level["sky_sun_interval"]) == 0:
            if self.auto_collect:
                self.sun += self.level["sky_sun_amount"]
                self.sun_made += self.level["sky_sun_amount"]
            else:
                x, y = int(self.rng.integers(self.cols)) + 0.5, int(self.rng.integers(self.rows)) + 0.5
                # Starts at the very top, so it can be picked up as soon as it is there
                self.suns.append(Sun(self.level["sky_sun_amount"], (x, 0.0), (x, y), to_ticks(SUN_FALL), 0))
        
        for sun in self.suns:
            sun.age += 1
            if sun.flying is not None:
                sun.flying -= 1
        self.suns = [sun for sun in self.suns if sun.flying is None or sun.flying > 0]

        for effect in self.effects:
            effect.ticks -= 1
        self.effects = [effect for effect in self.effects if effect.ticks > 0]
        
        while self.rising_graves and self.ticks >= to_ticks(self.rising_graves[0]["time"]):
            self.add_graves(self.rising_graves.pop(0)["graves"])
        if self.next_tides and self.ticks >= self.next_tides[0][0]:
            self._move_tide(self.next_tides.pop(0)[1])
        while self.winds and self.ticks >= to_ticks(self.winds[0]["time"]):
            self.blow(self.winds.pop(0)["rows"])
        # Time stands still for plants in ice, so everything they count it with moves along
        for row, col in self.ice:
            plant = self.grid[row][col]
            plant.born, plant.since, plant.ready_at = plant.born + 1, plant.since + 1, plant.ready_at + 1
        if self.stuck:
            self._update_stuck()
            for plant in self.stuck:
                if (plant.row, plant.col) not in self.ice:
                    plant.born, plant.since, plant.ready_at = plant.born + 1, plant.since + 1, plant.ready_at + 1
        self._spawn_zombies()
        self._sort_zombies()
        self._update_ground()
        if self.meals:
            self._update_meals()
        self._update_plants()
        self._update_projectiles()
        self._update_zombies()
        self._update_allies()
        for element in self.elements:
            if element["tick"]:
                element["tick"](self)
        self._update_mowers()
        
        # A mower clears its row once. After that, nothing stops the zombies there.
        if any(zombie.x < 0 and self.mowers[zombie.row] is None for zombie in self.zombies):
            self.status = LOST
        elif any(element["lost"] and element["lost"](self) for element in self.elements):
            self.status = LOST
        elif self.next_spawn == len(self.spawns) and not any(self._counts(zombie) for zombie in self.zombies) and not any(
            element["pending"] and element["pending"](self) for element in self.elements
        ):
            unmet = any(element["unmet"] and element["unmet"](self) for element in self.elements)
            self.status = LOST if unmet else WON
    
    # Whether it has to be gone to win
    def _counts(self, zombie):
        stats = self.zombie_types[zombie.name]
        return not stats["thing"] or stats["counts"]
    
    # The water takes along the plants that can't stand where they are anymore. Zombies didn't eat them, so nothing else happens.
    def _move_tide(self, tide):
        if tide == self.tide:
            return
        self.tide = tide
        for plant in self.plants:
            if not self.can_stand(plant.row, plant.col, plant.type):
                self.lose(plant)
                self.plants_lost += 1
                self.show("splash", plant.col, plant.row, 1, 1)
        for kind, row, col in list(self.ground):
            if kind in LIQUIDS and self.is_wet(col):
                del self.ground[kind, row, col]
    
    def _spawn_zombies(self):
        while self.next_spawn < len(self.spawns):
            spawn = self.spawns[self.next_spawn]
            if self.ticks < to_ticks(spawn["time"]):
                break
            
            # Zombies in a group share the row that the first of them got
            row = spawn["row"] if "row" in spawn else int(self.rng.integers(self.rows))
            zombie = self.add_zombie(spawn["zombie"], row, summoned=False)
            zombie.food = spawn.get("food", False)
            # Without a grave left, it comes from the right like the others
            if spawn.get("grave") and self.graves:
                grave = list(self.graves.values())[self.rng.integers(len(self.graves))]
                zombie.row, zombie.x, zombie.rising = grave.row, grave.x, to_ticks(RISE_SECONDS)
            if "ambush" in spawn and ELEMENTS[spawn["ambush"]]["arrive"]:
                ELEMENTS[spawn["ambush"]]["arrive"](self, zombie, spawn)
            self.next_spawn += 1
    
    def _sort_zombies(self):
        self.in_row = [[] for _ in range(self.rows)]
        self.covering = []
        for zombie in self.zombies:
            # Nothing can hit it in the air
            if zombie.flight is None:
                self.in_row[zombie.row].append(zombie)
                if self.zombie_types[zombie.name]["covers"]:
                    self.covering.append(zombie)
    
    # Takes away the zombies that died, and moves the ones that changed sides
    def _remove_zombies(self):
        if all(zombie.health > 0 and not zombie.charmed for zombie in self.zombies):
            return
        for zombie in self.zombies:
            if zombie.contagious and zombie.poisoned and zombie.health <= 0:
                self._spread_poison(zombie)
        for zombie in [zombie for zombie in self.zombies if zombie.health <= 0]:
            self._drop_food(zombie)
            rule = self.zombie_types[zombie.name]["died"]
            if rule and not zombie.blown_away:
                rule(self, zombie)
            for element in self.elements:
                if element["died"]:
                    element["died"](self, zombie)
        self.allies += [zombie for zombie in self.zombies if zombie.charmed and zombie.health > 0]
        self.zombies = [zombie for zombie in self.zombies if zombie.health > 0 and not zombie.charmed]
        self._sort_zombies()
    
    # The zombies around it get the poison for the time that was left, and can pass it on again
    def _spread_poison(self, zombie):
        col = min(max(int(zombie.x + ZOMBIE_WIDTH / 2), 0), self.cols - 1)
        for other in self.zombies_in_area(zombie.row, col, 1, 1, 1):
            self.poison(other, zombie.poisoned * TICK_SECONDS, zombie.poison)
            other.contagious = True
        self.show_area("gas", zombie.row, col, 1, 1, 1)
    
    def _update_ground(self):
        for key, patch in list(self.ground.items()):
            rule = self.plant_types[patch.type]["lies"]
            if rule and patch.kind not in ("fallen", "scorched"):
                rule(self, patch)
            if patch.ticks is not None:
                patch.ticks -= 1
                if patch.ticks <= 0:
                    del self.ground[key]
    
    def _update_plants(self):
        # Where the back of the last zombie in each row is, which decides whether plants shoot
        last = [max((zombie.x for zombie in zombies), default=-2) + ZOMBIE_WIDTH for zombies in self.in_row]
        # Plants that do damage shoot at graves and ice too
        last_target = last
        if self.obstacles:
            last_target = list(last)
            for obstacle in self.obstacles:
                last_target[obstacle.row] = max(last_target[obstacle.row], obstacle.x + ZOMBIE_WIDTH)
        
        for potato in self.hot_potatoes:
            self.plant_types[potato.type]["act"](self, potato)
        
        cold = "wind" in self.level
        for plant in self.plants:
            if plant.fed or (self.ice or self.stuck) and self.is_frozen(plant):
                continue
            stats = self.plant_types[plant.type]
            if stats["life_time"] and self.age(plant) >= stats["life_time"] and plant not in self.endangered:
                self.lose(plant)
                continue
            
            if cold and stats["warm_interval"] and (self.ticks - plant.born) % to_ticks(stats["warm_interval"]) == 0:
                self.warm(plant.row, plant.col, 1, 1, 1)
                self.show_area("warmth", plant.row, plant.col, 1, 1, 1, seconds=1.5)
            
            plant.timer = max(plant.timer - 1, 0)
            if plant.timer > 0:
                continue
            
            if stats["sun_amount"]:
                self.make_sun(self.sun_from(plant), plant.col + 0.5, plant.row + 0.4)
                plant.timer = to_ticks(stats["sun_interval"])
            
            if stats["act"]:
                stats["act"](self, plant)
            
            elif stats["range"] == "lane" and not stats["manual"]:
                x = plant.col + 0.5
                rows = self.rows_near(plant.row, stats["rows_each_side"])
                # Only shoot when a zombie, grave or ice in one of its rows is in front of the plant
                furthest = last_target if stats["damage"] else last
                if any(furthest[row] >= x for row in rows) and (
                    stats["reach"] is None or any(self.has_target(row, x, x + 0.5 + stats["reach"]) for row in rows)
                ):
                    for row in rows:
                        self.shoot(plant, row, x)
                    plant.timer = to_ticks(stats["attack_interval"])
            
            elif stats["fuse_time"]:
                self.explode(plant)
            
            elif stats["range"] == "area":
                targets = self.zombies_in_area(plant.row, plant.col, *stats["area"])
                if not stats["blocks_zombies"]:
                    # Such as Spikeweed, which can't reach what flies over it
                    targets = [zombie for zombie in targets if not zombie.flying]
                for zombie in targets:
                    self.damage(zombie, stats["damage"], stats["thaws"])
                hit_obstacle = self.damage_obstacles(plant.row, plant.col, *stats["area"], stats["damage"])
                if targets or hit_obstacle:
                    plant.timer = to_ticks(stats["attack_interval"])
                    if stats["effect"]:
                        self.show_area(stats["effect"], plant.row, plant.col, *stats["area"], seconds=0.4)
        
        self._remove_zombies()
    
    def _update_projectiles(self):
        flying = []
        for projectile in self.projectiles:
            stats = self.plant_types[projectile.type]
            if stats["fly"]:
                if stats["fly"](self, projectile):
                    flying.append(projectile)
                continue
            
            start = projectile.x
            projectile.x += projectile.speed * TICK_SECONDS
            if projectile.hostile:
                if self._fly_back(projectile, start):
                    flying.append(projectile)
                continue
            if projectile.rise:
                projectile.y += projectile.rise * TICK_SECONDS
                projectile.row = math.floor(projectile.y)
                if not 0 <= projectile.row < self.rows:
                    continue
            
            if self.covering and any(
                self.zombie_types[zombie.name]["covers"](self, zombie, projectile, start, projectile.x)
                for zombie in self.covering if zombie.health > 0 and not zombie.charmed
            ):
                continue
            
            # Check the whole distance covered this tick, so a fast projectile cannot jump over a zombie
            touched = self.zombies_between(projectile.row, min(start, projectile.x), max(start, projectile.x))
            if projectile.over_obstacles:
                touched = [zombie for zombie in touched if not self.zombie_types[zombie.name]["under_lobs"]]
            elif not stats["lobbed"]:
                touched = [zombie for zombie in touched if not zombie.submerged]
            # Something that does no damage has no use for graves and ice
            if (self.graves or self.ice) and projectile.damage and not projectile.over_obstacles:
                touched += self.obstacles_between(projectile.row, min(start, projectile.x), max(start, projectile.x))
            if projectile.hit:
                touched = [target for target in touched if target not in projectile.hit]
            # In the order it meets them
            touched.sort(key=lambda target: target.x, reverse=projectile.speed < 0)
            for target in touched[:projectile.targets]:
                projectile.targets -= 1
                if not self.strike(projectile, target):
                    # It was stopped, so it can't hit more or fly back either
                    projectile.targets, projectile.returns = 0, False
                    break
            
            # A boomerang turns around at the edge of the lawn or once it can't hit more, and hits again on the way back
            if projectile.returns and (projectile.targets == 0 or projectile.x > projectile.end):
                projectile.returns = False
                projectile.speed = -projectile.speed
                projectile.targets = stats["max_targets"]
                projectile.end = projectile.home
                projectile.hit = set()
            
            on_its_way = projectile.x <= projectile.end if projectile.speed > 0 else projectile.x > projectile.end
            if projectile.hostile or (on_its_way and projectile.targets > 0):
                flying.append(projectile)
        
        self.projectiles = flying
        self._remove_zombies()
    
    # A zombie sends a projectile back to the left, where it hits the first plant
    def reflect(self, projectile):
        projectile.hostile = True
        projectile.speed = -abs(projectile.speed)
        projectile.rise = 0
        projectile.y = projectile.row + 0.5
    
    # Returns whether it is still flying
    def _fly_back(self, projectile, start):
        for col in range(min(int(start), self.cols - 1), max(int(projectile.x), 0) - 1, -1):
            plant = self.grid[projectile.row][col]
            if plant is not None and self.plant_types[plant.type]["blocks_zombies"]:
                self.hurt_plant(plant, projectile.damage)
                return False
        return projectile.x > 0
    
    # A projectile hits a zombie, a grave or ice, and hurts everything around it if it splashes. Returns whether nothing stopped it.
    def strike(self, projectile, target):
        stats = self.plant_types[projectile.type]
        if not isinstance(target, Obstacle):
            rule = self.zombie_types[target.name]["struck"]
            if rule and rule(self, target, projectile):
                return False
        projectile.hit.add(target)
        if isinstance(target, Obstacle):
            self.damage_obstacle(target, projectile.damage)
        else:
            self.damage(target, projectile.damage, stats["thaws"])
            if stats["hit"]:
                stats["hit"](self, projectile, target)
        
        if stats["splash_damage"]:
            col = min(max(int(target.x + ZOMBIE_WIDTH / 2), 0), self.cols - 1)
            for other in self.zombies_in_area(target.row, col, 1, 1, 1):
                if other is not target:
                    self.damage(other, stats["splash_damage"], stats["thaws"])
                    if stats["hit"]:
                        stats["hit"](self, projectile, other)
            self.damage_obstacles(target.row, col, 1, 1, 1, stats["splash_damage"], already_hit=target)
            self.show_area(stats["effect"] or "blast", target.row, col, 1, 1, 1)
        return True
    
    def _update_zombies(self):
        # Some bring others while this goes on, and those only start to move in the next tick
        for zombie in list(self.zombies):
            zombie.shielded = max(zombie.shielded - 1, 0)
            if zombie.flight is not None:
                self._fly_on(zombie)
                continue
            if zombie.poisoned:
                zombie.poisoned -= 1
                self.damage(zombie, zombie.poison * TICK_SECONDS)
            # Something else may have killed or charmed it in this tick
            if zombie.health <= 0 or zombie.charmed:
                continue
            
            stats = self.zombie_types[zombie.name]
            if zombie.blown:
                zombie.blown -= 1
                if zombie.blown:
                    self.push_back(zombie, zombie.wind * TICK_SECONDS)
                    if stats["held"]:
                        stats["held"](self, zombie)
                    continue
            
            if zombie.storm is not None:
                zombie.x = max(zombie.x - STORM_SPEED * TICK_SECONDS, zombie.storm)
                if zombie.x <= zombie.storm or self.fields and self.field_at(zombie.x) is not None:
                    zombie.storm = None
                continue
            
            # How much of a tick it can use for walking and eating
            time = TICK_SECONDS
            if zombie.chilled or zombie.slowed:
                time /= 2
                zombie.chilled = max(zombie.chilled - 1, 0)
                zombie.slowed = max(zombie.slowed - 1, 0)
            if zombie.frozen or zombie.stunned or zombie.rising:
                zombie.rising = max(zombie.rising - 1, 0)
                zombie.frozen = max(zombie.frozen - 1, 0)
                zombie.stunned = max(zombie.stunned - 1, 0)
                if stats["held"]:
                    stats["held"](self, zombie)
                continue
            
            if stats["act"] and stats["act"](self, zombie, time):
                continue
            opponent = self._opponent(zombie, self.allies) if self.allies else None
            if opponent is not None:
                zombie.eating = True
                self.damage(opponent, (stats["smash"] or stats["damage_per_second"]) * zombie.bite * time)
                continue
            if zombie.backward:
                self.walk_back(zombie, time)
            else:
                self.advance(zombie, time)
        
        self._remove_zombies()
    
    def _bite(self, zombie, plant, damage):
        rules = self.plant_types[plant.type]
        self._wear(plant, damage)
        if rules["bitten"] and not plant.fed:
            rules["bitten"](self, plant, zombie)
        # Being bitten may have used it up already
        if plant.health <= 0 and plant in (layer[plant.row][plant.col] for layer in (self.grid, self.pads, self.tops)):
            self.crush(plant)
            if rules["eaten"]:
                rules["eaten"](self, plant, zombie)
    
    # The zombie from the other side that this one runs into
    def _opponent(self, zombie, others):
        for other in others:
            if other.row == zombie.row and other.flight is None and other.health > 0 and abs(other.x - zombie.x) <= ZOMBIE_WIDTH:
                return other
        return None
    
    # Zombies on our side walk to the right, fight the ones they meet and leave the lawn
    def _update_allies(self):
        if not self.allies:
            return
        for ally in self.allies:
            stats = self.zombie_types[ally.name]
            opponent = self._opponent(ally, self.zombies)
            ally.eating = opponent is not None
            if ally.eating:
                self.damage(opponent, stats["damage_per_second"] * TICK_SECONDS)
            else:
                ally.x += stats["speed"] * TICK_SECONDS
        self.allies = [ally for ally in self.allies if ally.health > 0 and ally.x <= self.cols]
        self._remove_zombies()

    def _update_mowers(self):
        for row, mower in enumerate(self.mowers):
            if mower is None:
                continue
            if any(zombie.row == row and zombie.x < 0 and zombie.flight is None for zombie in self.zombies):
                mower.moving = True
            if mower.moving:
                mower.x += MOWER_SPEED * TICK_SECONDS
                for zombie in self.zombies:
                    if zombie.row == row and zombie.x <= mower.x + MOWER_WIDTH and zombie.flight is None:
                        # Also for zombies that belong to this one
                        zombie.health = 0
                        self._drop_food(zombie)
                self.zombies = [zombie for zombie in self.zombies if zombie.health > 0]
                if mower.x > self.cols:
                    self.mowers[row] = None
