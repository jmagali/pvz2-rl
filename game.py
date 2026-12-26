"""The simulated game. It knows nothing about pygame or Gymnasium, so it can run at full speed."""
import json
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from levels import random_level

ATTRIBUTES = Path(__file__).parent / "attributes"

# Each world has a file with its plants in attributes/plants. A plant's number is its position in all of these
# files together, in this order, so adding a plant also changes the numbers of the plants in later worlds.
WORLDS = (
    "players_house", "ancient_egypt", "pirate_seas", "wild_west", "far_future", "dark_ages", "big_wave_beach",
    "frostbite_caves", "lost_city", "neon_mixtape_tour", "jurassic_marsh", "modern_day", "gem_plants"
)

# The game moves in small ticks so that peas and zombies cannot skip past each other.
# Every timer is counted in whole ticks, which avoids decimal rounding errors building up.
TICKS_PER_SECOND = 10
TICK_SECONDS = 1 / TICKS_PER_SECOND

# How far a zombie's body extends behind its front edge, in cells
ZOMBIE_WIDTH = 0.6

# Most plants that can be brought into a level
SEED_SLOTS = 7

# Lawn mowers wait just left of the lawn. Speed is in cells per second.
MOWER_WIDTH = 0.5
MOWER_SPEED = 5

# What a plant in attributes/plants does not mention. Times are in seconds, and distances in cells.
PLANT_DEFAULTS = {
    "damage": None, "attack_interval": None, "projectile_speed": None, "range": None,
    "projectiles": 1,       # Fired after each other in one shot
    "max_targets": 1,       # Zombies that one projectile can hit
    "returns": False,       # Whether projectiles fly back, like a boomerang
    "lobbed": False,        # Whether projectiles are thrown in an arc. Only changes how they look.
    "rows_each_side": 0,    # Rows above and below that are shot at too
    "area": None,           # For range "area": rows above and below, cells behind, and cells ahead
    "manual": False,        # Whether it only shoots when a person clicks it. The AI can't bring these.
    "splash_damage": None,  # For zombies in the 3 x 3 cells around the one that was hit
    "thaws": False,         # Whether its fire melts frozen zombies
    "fuse_time": None,      # Explodes once after this time, and is then used up
    "butter_chance": 0, "butter_damage": None, "butter_time": None,
    "freeze_time": None,
    "knockback": None, "sleep_time": None,
    "sun_amount": None, "sun_interval": None,
    "blocks_zombies": True
}

# How long sun takes to fall from the sky, to pop out of a plant, and to fly to the counter, in seconds
SUN_FALL = 3.5
SUN_POP = 0.6
SUN_FLY = 0.8
# How high it jumps when it pops out of a plant, in cells
SUN_HOP = 0.4

# How long an explosion stays visible, in seconds
BLAST_SECONDS = 0.6

# How far apart the peas of one shot fly, in cells
SHOT_GAP = 0.3

# The plants are chosen before the level starts, and no game time passes until then
CHOOSING = "choosing"
PLAYING = "playing"
WON = "won"
LOST = "lost"

# The level name that makes up a new level for every game
RANDOM_LEVEL = "random"

# Like dict(), but refuses equal names. JSON quietly keeps only the last one, so a plant that was added twice
# would lose its first stats without anyone noticing.
def unique_names(pairs):
    data = {}
    for name, value in pairs:
        if name in data:
            raise ValueError(f"{name} is listed twice in the attributes folder")
        data[name] = value
    return data

def read_json(name):
    with open(ATTRIBUTES / f"{name}.json", encoding="utf-8") as file:
        return json.load(file, object_pairs_hook=unique_names)

# The files are only read once, because every training level creates a new Game. What was read is kept as text,
# so that load_attributes gives everyone a copy of their own. Changing that copy can't affect another game.
@lru_cache(maxsize=None)
def attributes_text(name):
    if name == "plants":
        return json.dumps(unique_names(plant for world in WORLDS for plant in read_json(f"plants/{world}").items()))
    return json.dumps(read_json(name))

# "plants" gives the plants of all worlds together
def load_attributes(name):
    return json.loads(attributes_text(name))

def to_ticks(seconds):
    return round(seconds * TICKS_PER_SECOND)

# Positions are measured in cells: x = 0 is the house side and x = cols is the right edge of the lawn
@dataclass
class Plant:
    type: int       # Index into Game.plant_types
    row: int
    col: int
    health: float
    timer: int      # Ticks until it can shoot or make sun again
    made_sun: bool = False  # Whether it made sun in the latest tick
    side: int = 1   # Which way it last punched: 1 to the right, -1 to the left

# eq=False compares zombies by identity, because two different ones can have the same numbers
@dataclass(eq=False)
class Zombie:
    name: str
    row: int
    x: float        # Front edge, the side that faces the house
    health: float
    eating: bool = False
    frozen: int = 0 # Ticks until it can move again, because of ice or butter
    buttered: bool = False  # Whether that is because of butter

@dataclass
class Projectile:
    type: int       # The plant that shot it
    row: int
    x: float
    speed: float    # Cells per second, negative when flying back to the left
    damage: float
    targets: int    # How many more zombies it can hit
    home: float     # Where it was shot from
    aim: float      # Where the closest zombie was when it was shot
    butter: bool = False
    returns: bool = False   # Whether it still has to turn around, like a boomerang
    hit: set = field(default_factory=set)   # The zombies it already hit in this direction

# Sun on the lawn, waiting to be picked up. Only used when it isn't collected automatically.
@dataclass(eq=False)
class Sun:
    amount: int
    start: tuple    # (x, y) where it appears
    landing: tuple  # (x, y) where it comes to rest
    travel: int     # Ticks between those two
    hop: float      # How high it jumps on the way
    age: int = 0
    flying: int | None = None   # Ticks until it reaches the counter, once it is picked up

    # Where it is, "progress" of the way through the latest tick
    def position(self, progress=1.0):
        done = min(max(self.age - 1 + progress, 0) / self.travel, 1)
        x, y = (a + (b - a) * done for a, b in zip(self.start, self.landing))
        return x, y - self.hop * 4 * done * (1 - done)

# An explosion. It has done its damage already, and is only kept to draw it.
@dataclass
class Blast:
    row: int
    col: int
    ticks: int

@dataclass
class Mower:
    row: int
    x: float = -MOWER_WIDTH # Left edge
    moving: bool = False

class Game:
    def __init__(self, rows, cols, rng, level="level_1"):
        self.rows = rows
        self.cols = cols
        self.rng = rng
        
        # A plant's number is its position in here
        plants = load_attributes("plants")
        self.plant_names = list(plants)
        self.plant_types = [PLANT_DEFAULTS | stats for stats in plants.values()]
        self.zombie_types = load_attributes("zombies")
        
        if level == RANDOM_LEVEL:
            self.level = random_level(rng, self.zombie_types)
        else:
            self.level = load_attributes("levels")[level]
        self.spawns = sorted(self.level["spawns"], key=lambda spawn: spawn["time"])
        self.next_spawn = 0
        
        self.ticks = 0
        self.status = CHOOSING
        # Plant numbers, in the order of the seed slots
        self.chosen = []
        self.slots = min(SEED_SLOTS, len(self.plant_types))
        self.sun = self.level["starting_sun"]
        # The AI gets its sun right away. For a person, it appears on the lawn to be picked up.
        self.auto_collect = True
        self.suns = []
        # Ticks until each plant can be placed again
        self.recharge = [0] * len(self.plant_types)
        self.grid = [[None] * cols for _ in range(rows)]
        self.zombies = []
        self.projectiles = []
        self.blasts = []
        # One for each row. A used mower is None.
        self.mowers = [Mower(row) for row in range(rows)]
    
    @property
    def seconds(self):
        return self.ticks * TICK_SECONDS
    
    @property
    def plants(self):
        return [plant for row in self.grid for plant in row if plant is not None]
    
    # Health of every zombie that is still alive or has yet to spawn
    @property
    def zombie_health_left(self):
        waiting = sum(self.zombie_types[spawn["zombie"]]["max_health"] for spawn in self.spawns[self.next_spawn:])
        return waiting + sum(zombie.health for zombie in self.zombies)
    
    # Takes a plant along, or puts it back. Returns whether that was allowed.
    def choose(self, plant_type):
        if self.status != CHOOSING:
            return False
        if plant_type in self.chosen:
            self.chosen.remove(plant_type)
        elif len(self.chosen) < self.slots:
            self.chosen.append(plant_type)
        else:
            return False
        return True
    
    # Starts the level with the chosen plants
    def start(self):
        if self.status != CHOOSING or not self.chosen:
            return False
        self.status = PLAYING
        return True
    
    # Whether the plant was brought along, its seed has recharged and there is enough sun for it
    def is_ready(self, plant_type):
        return plant_type in self.chosen and self.recharge[plant_type] == 0 and self.sun >= self.plant_types[plant_type]["sun_cost"]

    def can_place(self, row, col, plant_type):
        return self.status == PLAYING and self.grid[row][col] is None and self.is_ready(plant_type)
    
    # Returns whether the plant was placed
    def place(self, row, col, plant_type):
        if not self.can_place(row, col, plant_type):
            return False
        
        stats = self.plant_types[plant_type]
        self.sun -= stats["sun_cost"]
        self.recharge[plant_type] = to_ticks(stats["seed_recharge_time"])
        # Shooters are ready immediately, sun producers and bombs have to wait first
        timer = to_ticks(stats["sun_interval"] or stats["fuse_time"] or 0)
        self.grid[row][col] = Plant(plant_type, row, col, stats["max_health"], timer)
        return True
    
    # Returns whether there was a plant to remove. No sun is refunded.
    def remove(self, row, col):
        if self.status != PLAYING or self.grid[row][col] is None:
            return False
        
        self.grid[row][col] = None
        return True
    
    # Picks up a sun from the lawn. It counts right away, and then flies to the counter.
    def collect(self, sun):
        if self.status != PLAYING or sun.flying is not None:
            return False
        self.sun += sun.amount
        sun.flying = to_ticks(SUN_FLY)
        return True

    # Shoots with a plant that waits for a click. Returns whether it was loaded.
    def fire(self, row, col):
        plant = self.grid[row][col]
        if self.status != PLAYING or plant is None or plant.timer > 0:
            return False
        stats = self.plant_types[plant.type]
        if not stats["manual"]:
            return False
        self._shoot(plant, stats, row, col + 0.5)
        plant.timer = to_ticks(stats["attack_interval"])
        return True
    
    # Sends off the mower in this row. Returns whether there was one waiting.
    def release_mower(self, row):
        mower = self.mowers[row]
        if self.status != PLAYING or mower is None or mower.moving:
            return False
        mower.moving = True
        return True
    
    # Moves the game forward by one tick
    def tick(self):
        if self.status != PLAYING:
            return
        
        self.ticks += 1
        self.recharge = [max(ticks - 1, 0) for ticks in self.recharge]
        
        if self.ticks % to_ticks(self.level["sky_sun_interval"]) == 0:
            if self.auto_collect:
                self.sun += self.level["sky_sun_amount"]
            else:
                x, y = int(self.rng.integers(self.cols)) + 0.5, int(self.rng.integers(self.rows)) + 0.5
                # Starts at the very top, so it can be picked up as soon as it is there
                self.suns.append(Sun(self.level["sky_sun_amount"], (x, 0.0), (x, y), to_ticks(SUN_FALL), 0))
        
        for sun in self.suns:
            sun.age += 1
            if sun.flying is not None:
                sun.flying -= 1
        self.suns = [sun for sun in self.suns if sun.flying is None or sun.flying > 0]

        for blast in self.blasts:
            blast.ticks -= 1
        self.blasts = [blast for blast in self.blasts if blast.ticks > 0]
        
        self._spawn_zombies()
        self._update_plants()
        self._update_projectiles()
        self._update_zombies()
        self._update_mowers()
        
        # A mower clears its row once. After that, nothing stops the zombies there.
        if any(zombie.x < 0 and self.mowers[zombie.row] is None for zombie in self.zombies):
            self.status = LOST
        elif self.next_spawn == len(self.spawns) and not self.zombies:
            self.status = WON
    
    def _spawn_zombies(self):
        while self.next_spawn < len(self.spawns):
            spawn = self.spawns[self.next_spawn]
            if self.ticks < to_ticks(spawn["time"]):
                break
            
            row = int(self.rng.integers(self.rows))
            health = self.zombie_types[spawn["zombie"]]["max_health"]
            self.zombies.append(Zombie(spawn["zombie"], row, float(self.cols), health))
            self.next_spawn += 1
    
    def _update_plants(self):
        # Where the back of the last zombie in each row is, which decides whether plants shoot
        reach = [-1.0] * self.rows
        for zombie in self.zombies:
            reach[zombie.row] = max(reach[zombie.row], zombie.x + ZOMBIE_WIDTH)
        
        for plant in self.plants:
            stats = self.plant_types[plant.type]
            plant.timer = max(plant.timer - 1, 0)
            plant.made_sun = False
            if plant.timer > 0:
                continue
            
            if stats["sun_amount"]:
                if self.auto_collect:
                    self.sun += stats["sun_amount"]
                else:
                    # One sun for every 50, next to each other
                    for i in range(stats["sun_amount"] // 50):
                        landing = (plant.col + 0.75 - i * 0.5, plant.row + 0.75)
                        self.suns.append(Sun(50, (plant.col + 0.5, plant.row + 0.4), landing, to_ticks(SUN_POP), SUN_HOP))
                plant.made_sun = True
                plant.timer = to_ticks(stats["sun_interval"])
            
            if stats["range"] == "lane" and not stats["manual"]:
                x = plant.col + 0.5
                rows = self._rows_near(plant.row, stats["rows_each_side"])
                # Only shoot when a zombie in one of its rows is in front of the plant
                if any(reach[row] >= x for row in rows):
                    for row in rows:
                        self._shoot(plant, stats, row, x)
                    plant.timer = to_ticks(stats["attack_interval"])
            
            elif stats["range"] == "close":
                self._punch(plant, stats)
            
            elif stats["range"] == "area":
                targets = self._zombies_in_area(plant.row, plant.col, *stats["area"])
                for zombie in targets:
                    self._damage(zombie, stats["damage"], stats["thaws"])
                if stats["fuse_time"]:
                    self.blasts.append(Blast(plant.row, plant.col, to_ticks(BLAST_SECONDS)))
                    self.grid[plant.row][plant.col] = None
                elif targets:
                    plant.timer = to_ticks(stats["attack_interval"])
        
        self.zombies = [z for z in self.zombies if z.health > 0]
    
    # The row itself and the ones around it, without those outside the lawn
    def _rows_near(self, row, each_side):
        return range(max(row - each_side, 0), min(row + each_side + 1, self.rows))
    
    def _zombies_in_area(self, row, col, rows_each_side, behind, ahead):
        rows = self._rows_near(row, rows_each_side)
        return [
            z for z in self.zombies
            if z.row in rows and z.health > 0
            and z.x <= col + 1 + ahead and z.x + ZOMBIE_WIDTH >= col - behind
        ]
    
    def _damage(self, zombie, damage, thaws=False):
        zombie.health -= damage
        # Fire melts ice, but not butter
        if thaws and not zombie.buttered:
            zombie.frozen = 0
    
    # Hurts the other zombies around the one that was hit
    def _splash(self, target, damage):
        col = min(max(int(target.x + ZOMBIE_WIDTH / 2), 0), self.cols - 1)
        for zombie in self._zombies_in_area(target.row, col, 1, 1, 1):
            if zombie is not target:
                self._damage(zombie, damage)
        self.blasts.append(Blast(target.row, col, to_ticks(BLAST_SECONDS)))
    
    def _shoot(self, plant, stats, row, x):
        aim = min((z.x for z in self.zombies if z.row == row and z.x + ZOMBIE_WIDTH >= x), default=self.cols)
        for i in range(stats["projectiles"]):
            butter = stats["butter_chance"] > 0 and self.rng.random() < stats["butter_chance"]
            self.projectiles.append(Projectile(
                plant.type, row, x - i * SHOT_GAP, stats["projectile_speed"], stats["butter_damage"] if butter else stats["damage"],
                stats["max_targets"], x, aim, butter, stats["returns"]
            ))
    
    # Hits the closest zombie that is in the plant's own cell or the ones right in front of and behind it
    def _punch(self, plant, stats):
        middle = plant.col + 0.5
        near = [
            z for z in self.zombies
            if z.row == plant.row and z.health > 0
            and z.x <= plant.col + 2 and z.x + ZOMBIE_WIDTH >= plant.col - 1
        ]
        if near:
            target = min(near, key=lambda z: abs(z.x + ZOMBIE_WIDTH / 2 - middle))
            target.health -= stats["damage"]
            plant.side = 1 if target.x + ZOMBIE_WIDTH / 2 >= middle else -1
            plant.timer = to_ticks(stats["attack_interval"])
    
    def _update_projectiles(self):
        flying = []
        for projectile in self.projectiles:
            start = projectile.x
            projectile.x += projectile.speed * TICK_SECONDS
            
            # Check the whole distance covered this tick, so a fast projectile cannot jump over a zombie
            left, right = min(start, projectile.x), max(start, projectile.x)
            touched = [
                z for z in self.zombies
                if z.row == projectile.row and z.health > 0 and z not in projectile.hit
                and z.x <= right and z.x + ZOMBIE_WIDTH >= left
            ]
            # In the order it meets them
            touched.sort(key=lambda z: z.x, reverse=projectile.speed < 0)
            for zombie in touched[:projectile.targets]:
                self._damage(zombie, projectile.damage)
                if projectile.butter:
                    zombie.frozen = max(zombie.frozen, to_ticks(self.plant_types[projectile.type]["butter_time"]))
                    zombie.buttered = True
                    zombie.eating = False
                projectile.hit.add(zombie)
                if self.plant_types[projectile.type]["splash_damage"]:
                    self._splash(zombie, self.plant_types[projectile.type]["splash_damage"])
                projectile.targets -= 1
            
            # A boomerang turns around at the edge of the lawn or once it can't hit more, and hits again on the way back
            if projectile.returns and (projectile.targets == 0 or projectile.x > self.cols):
                projectile.returns = False
                projectile.speed = -projectile.speed
                projectile.targets = self.plant_types[projectile.type]["max_targets"]
                projectile.hit = set()
            
            on_its_way = projectile.x <= self.cols if projectile.speed > 0 else projectile.x > projectile.home
            if on_its_way and projectile.targets > 0:
                flying.append(projectile)
        
        self.projectiles = flying
        self.zombies = [z for z in self.zombies if z.health > 0]
    
    def _update_zombies(self):
        for zombie in self.zombies:
            if zombie.frozen:
                zombie.frozen -= 1
                continue
            zombie.buttered = False
            
            stats = self.zombie_types[zombie.name]
            col = int(zombie.x)
            plant = self.grid[zombie.row][col] if 0 <= zombie.x < self.cols else None
            
            # Iceberg Lettuce is used up by the first zombie that steps on it
            if plant is not None and self.plant_types[plant.type]["freeze_time"]:
                zombie.frozen = to_ticks(self.plant_types[plant.type]["freeze_time"])
                zombie.eating = False
                self.grid[plant.row][plant.col] = None
                continue
            
            # Spring Bean throws it back, and then sleeps. Zombies can eat it until it wakes up.
            if plant is not None and self.plant_types[plant.type]["knockback"] and plant.timer == 0:
                zombie.x = min(zombie.x + self.plant_types[plant.type]["knockback"], float(self.cols))
                zombie.eating = False
                plant.timer = to_ticks(self.plant_types[plant.type]["sleep_time"])
                continue
            
            zombie.eating = plant is not None and self.plant_types[plant.type]["blocks_zombies"]
            if zombie.eating:
                plant.health -= stats["damage_per_second"] * TICK_SECONDS
                if plant.health <= 0:
                    self.grid[plant.row][plant.col] = None
            else:
                zombie.x -= stats["speed"] * TICK_SECONDS
    
    def _update_mowers(self):
        for row, mower in enumerate(self.mowers):
            if mower is None:
                continue
            if any(zombie.row == row and zombie.x < 0 for zombie in self.zombies):
                mower.moving = True
            if mower.moving:
                mower.x += MOWER_SPEED * TICK_SECONDS
                self.zombies = [z for z in self.zombies if z.row != row or z.x > mower.x + MOWER_WIDTH]
                if mower.x > self.cols:
                    self.mowers[row] = None
