"""The simulated game. It knows nothing about pygame or Gymnasium, so it can run at full speed."""
import json
from dataclasses import dataclass
from pathlib import Path
from levels import random_level

ATTRIBUTES = Path(__file__).parent / "attributes"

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

# The plants are chosen before the level starts, and no game time passes until then
CHOOSING = "choosing"
PLAYING = "playing"
WON = "won"
LOST = "lost"

# The level name that makes up a new level for every game
RANDOM_LEVEL = "random"

def load_attributes(name):
    with open(ATTRIBUTES / f"{name}.json", encoding="utf-8") as file:
        return json.load(file)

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

@dataclass
class Zombie:
    name: str
    row: int
    x: float        # Front edge, the side that faces the house
    health: float
    eating: bool = False

@dataclass
class Projectile:
    row: int
    x: float
    speed: float    # Cells per second
    damage: float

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
        
        # A plant's number is its position in plants.json
        plants = load_attributes("plants")
        self.plant_names = list(plants)
        self.plant_types = list(plants.values())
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
        # Ticks until each plant can be placed again
        self.recharge = [0] * len(self.plant_types)
        self.grid = [[None] * cols for _ in range(rows)]
        self.zombies = []
        self.projectiles = []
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
        # Shooters are ready immediately, sun producers have to wait a full interval first
        timer = to_ticks(stats["sun_interval"]) if stats["sun_interval"] else 0
        self.grid[row][col] = Plant(plant_type, row, col, stats["max_health"], timer)
        return True
    
    # Returns whether there was a plant to remove. No sun is refunded.
    def remove(self, row, col):
        if self.status != PLAYING or self.grid[row][col] is None:
            return False
        
        self.grid[row][col] = None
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
            self.sun += self.level["sky_sun_amount"]
        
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
            
            # Sun goes straight to the counter, so the AI does not have to collect it
            if stats["sun_amount"]:
                self.sun += stats["sun_amount"]
                plant.made_sun = True
                plant.timer = to_ticks(stats["sun_interval"])
            
            if stats["damage"]:
                x = plant.col + 0.5
                # Only shoot when a zombie in this row is in front of the plant
                if reach[plant.row] >= x:
                    self.projectiles.append(Projectile(plant.row, x, stats["projectile_speed"], stats["damage"]))
                    plant.timer = to_ticks(stats["attack_interval"])
    
    def _update_projectiles(self):
        flying = []
        for projectile in self.projectiles:
            start = projectile.x
            projectile.x += projectile.speed * TICK_SECONDS
            
            # Check the whole distance covered this tick, so a fast projectile cannot jump over a zombie
            hit = [
                z for z in self.zombies
                if z.row == projectile.row and z.health > 0
                and z.x <= projectile.x and z.x + ZOMBIE_WIDTH >= start
            ]
            if hit:
                min(hit, key=lambda z: z.x).health -= projectile.damage
            elif projectile.x <= self.cols:
                flying.append(projectile)
        
        self.projectiles = flying
        self.zombies = [z for z in self.zombies if z.health > 0]
    
    def _update_zombies(self):
        for zombie in self.zombies:
            stats = self.zombie_types[zombie.name]
            col = int(zombie.x)
            plant = self.grid[zombie.row][col] if 0 <= zombie.x < self.cols else None
            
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
