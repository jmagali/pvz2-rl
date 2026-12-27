"""Everything that can be on the lawn, and the units it is measured in. game.py makes these pieces do something."""
from dataclasses import dataclass, field

# The game moves in small ticks so that peas and zombies cannot skip past each other.
# Every timer is counted in whole ticks, which avoids decimal rounding errors building up.
TICKS_PER_SECOND = 10
TICK_SECONDS = 1 / TICKS_PER_SECOND

# How far a zombie's body extends behind its front edge, in cells
ZOMBIE_WIDTH = 0.6

# How much damage a grave can take
GRAVE_HEALTH = 700
# How much sun a grave with a sun on it leaves
GRAVE_SUN = 100
# How much damage the ice around a frozen plant can take
ICE_HEALTH = 600
# How many cold winds it takes until a plant is frozen solid. Before that it only has frost on it, and works as usual.
FROST_STAGES = 3
# How much health one pulse of heat from a fire plant takes from that ice
MELT_DAMAGE = ICE_HEALTH / 3
# How long a cold wind is seen coming before it hits, and how long it is shown blowing after that, in seconds
WIND_WARNING = 2
WIND_SECONDS = 1.5
# How long something takes to come out of the ground, in seconds
RISE_SECONDS = 1
# How fast a storm carries zombies, in cells per second. The wiki only says "extremely fast", so this is a guess.
STORM_SPEED = 2
# How long an ambush is announced before it comes, in seconds. A guess.
AMBUSH_WARNING = 2

# How many times as fast zombies run after a T. Rex roared. The wiki gives no number, so this is a guess.
HURRY = 2
# The kinds of dinosaurs, in the order in which the AI sees them
DINOSAURS = "raptor", "stegosaurus", "pterodactyl", "t_rex", "ankylosaurus"

# The special tiles, which come from the files in elements. A tile can only be one of these. The AI has a layer for each of them,
# so taking an element away doesn't change the shape of the network.
#   plank, sea                      In Pirate Seas: a plank over the water, and the water without one
#   rail, cart                      In Wild West: the track of a minecart, and the tile where the cart is now
#   cross, triangle, square, plus   In Far Future: power tiles with these symbols
#   circle                          The power tiles that Tile Turnip makes in any world
#   up, down                        In Frostbite Caves: slider tiles, which send zombies to the row above or below
#   flame, boulder                  In Lost City: traps. Gold tiles are a Patch, because Gold Leaf makes them too.
#   portal                          In Modern Day: where a portal is open
#   mold                            In special levels of any world, see simulation/challenges
TILES = "plank", "sea", "rail", "cart", "cross", "triangle", "square", "plus", "circle", "up", "down", "flame", "boulder", "portal", "mold"
# Nothing can be planted on these
CLOSED_TILES = "sea", "rail", "up", "down", "portal", "mold"

# Lawn mowers wait just left of the lawn. Speed is in cells per second.
MOWER_WIDTH = 0.5
MOWER_SPEED = 5

# How long sun takes to fall from the sky, to pop out of a plant, and to fly to the counter, in seconds
SUN_FALL = 3.5
SUN_POP = 0.6
SUN_FLY = 0.8
# How high it jumps when it pops out of a plant, in cells
SUN_HOP = 0.4
# Plants drop one sun for every 50, and a smaller one for what is left
NORMAL_SUN = 50

# Hurt zombies that drop sun do so in steps of this much
SMALLEST_SUN = 5

# The most that a plant can cost. Only Tile Turnip gets there.
MOST_SUN = 9900

# How many plants a conveyor belt can hold. It takes the place of the seed packets.
BELT_SIZE = 7

# The most plant food that can be kept
MAX_PLANT_FOOD = 3

# How long an explosion stays visible, in seconds
BLAST_SECONDS = 0.6

def to_ticks(seconds):
    return round(seconds * TICKS_PER_SECOND)

# Splits an amount of sun into the suns that are shown, such as 75 into 50 and 25
def sun_pieces(amount):
    pieces = [NORMAL_SUN] * int(amount // NORMAL_SUN)
    if amount % NORMAL_SUN:
        pieces.append(amount % NORMAL_SUN)
    return pieces

# Positions are measured in cells: x = 0 is the house side and x = cols is the right edge of the lawn.
# eq=False compares pieces by identity, because two different ones can have the same numbers.
@dataclass(eq=False)
class Plant:
    type: int       # Index into Game.plant_types
    row: int
    col: int
    health: float
    timer: int      # Ticks until it can shoot, make sun or do something else again
    max_health: float
    born: int       # The tick it was planted in
    count: int = 1  # Heads, leaves or charges it has, for plants with more than one
    side: int = 1   # Which way it last punched: 1 to the right, -1 to the left
    since: int = 0  # For its rules: the tick when something last happened, such as growing a leaf
    ready_at: int = 0   # The tick it can attack in again, for plants whose rules have to run in every tick
    frost: int = 0      # How many cold winds hit it, always less than FROST_STAGES. With the last one it gets an Ice block instead.
    # It does nothing while one of these two counts. Game.stuck lists the plants they belong to.
    enchanted: "Zombie | None" = None   # The zombie that turned it into a sheep. It ends with that zombie.
    lulled: int = 0     # Ticks until it wakes up
    # What plant food does to it. While "fed" is true, it is busy with that and nothing can hurt it.
    fed: bool = False
    armor: float = 0    # Damage that its armor can still take
    boosted: bool = False   # Whether it stays stronger, for plants whose effect only starts later or never ends

# On its way through the air, such as an imp that was thrown. Nothing can hit it until it lands.
@dataclass(eq=False)
class Flight:
    ticks: int      # Ticks until it lands
    total: int      # Ticks it takes in all
    start: tuple    # (x, row) where it started
    height: float   # How high it gets, in cells

@dataclass(eq=False)
class Zombie:
    name: str
    row: int
    x: float        # Front edge, the side that faces the house
    health: float
    eating: bool = False
    # It can't move while one of these three is above 0. Fire only melts the ice.
    frozen: int = 0     # Ticks until the ice is gone
    stunned: int = 0    # Ticks until it recovers from butter, gas or a blow
    rising: int = 0     # Ticks until it is out of the ground, for zombies from graves. It can be hurt already.
    buttered: bool = False  # Whether butter stunned it, which only changes how it looks
    # It walks and eats at half speed while one of these two is above 0. Fire only ends the chill.
    chilled: int = 0
    slowed: int = 0
    # It is blown to the right while "blown" is above 0, and does nothing else. In its last tick it can move again.
    blown: int = 0
    wind: float = 0     # Cells per second
    poisoned: int = 0   # Ticks until the poison wears off
    poison: float = 0   # Damage the poison does per second
    contagious: bool = False    # Whether its poison goes on to the zombies around it when it dies
    weakness: float = 1 # How many times the normal damage it takes
    bite: float = 1     # How many times the normal damage its bites do
    charmed: bool = False   # Whether it changed sides, and now walks to the right to fight other zombies
    sun_rate: float = 0 # Sun it drops for every point of damage it takes
    sun_left: float = 0 # Sun it can still drop
    sun_owed: float = 0 # Sun it should have dropped already, but that is too little to show
    # For its rules in zombie_rules, which say what they mean
    timer: int = 0
    stage: int = 0
    gear: float = 0
    load: list = field(default_factory=list)    # What it pushes in front of itself, from left to right
    owner: "Zombie | None" = None               # Who pushes it, or whom it belongs to
    swing: float = 0                # Seconds since its last blow, for zombies that smash plants
    pace: float | None = None       # Cells per second, or None for the speed in its stats
    flying: str | None = None       # "low" is over plants that zombies walk over anyway, "high" is over all but tall plants
    submerged: bool = False         # Straight shots go over it
    shielded: int = 0               # Ticks in which nothing can hurt it
    blown_away: bool = False        # Whether it left the lawn, with everything that would come out of it when it dies
    immune: tuple = ()              # The same as "immune" in its stats, for what its rules can change
    flight: Flight | None = None    # While it is thrown through the air
    food: bool = False              # Whether it glows green and leaves plant food when it dies
    summoned: bool = False          # Whether it wasn't on the list of the level, so that it doesn't count for the reward
    storm: float | None = None      # A storm takes it along until it is here, over all plants. It can be hurt on the way.
    backward: bool = False          # Whether it walks to the right, and eats the plants it meets from behind
    hurried: bool = False           # A T. Rex roared at it, so that it runs until it meets a plant or gets cold
    came_from: float | None = None  # Where it was a tick ago, to draw what is in between

@dataclass(eq=False)
class Projectile:
    type: int       # The plant that shot it
    row: int
    x: float
    speed: float    # Cells per second, negative when flying to the left
    damage: float
    targets: int    # How many more zombies it can hit
    home: float     # Where it was shot from
    aim: float      # Where the closest zombie was when it was shot
    end: float      # Where it disappears, if it is still flying then
    y: float        # Its height on the lawn, in rows. The middle of row 0 is 0.5.
    rise: float = 0 # Rows per second, for projectiles that cross rows: above 0 is down, below 0 is up
    look: int = 0   # Which version of its drawing it shows, such as butter instead of corn
    returns: bool = False   # Whether it still has to turn around, like a boomerang
    hit: set = field(default_factory=set)   # The zombies it already hit in this direction
    # For projectiles that follow a zombie
    target: Zombie | None = None
    expires: int | None = None  # The tick it disappears in if it hasn't hit anything
    over_obstacles: bool = False    # Whether it flies over graves and ice, like lobbed shots that are aimed at a zombie
    hostile: bool = False   # Whether a zombie sent it back, so that it hits plants
    size: float = 1         # How many times as big as usual it is drawn, such as for giant peas

# Stops straight shots. It is as wide as a zombie and also has an x, so that a shot can meet either of them.
@dataclass(eq=False)
class Obstacle:
    row: int
    col: int
    health: float
    
    @property
    def x(self):
        return self.col + (1 - ZOMBIE_WIDTH) / 2

# A tombstone. It takes up its tile, but zombies walk past it.
@dataclass(eq=False)
class Grave(Obstacle):
    health: float = GRAVE_HEALTH
    gift: str | None = None # What it leaves when it is destroyed: "sun", "food" or nothing
    born: int | None = None # The tick it started to rise in, or None if it was there at the start. Only changes how it looks.

# A zombie in a block of ice, from the start of a level. It works like a grave, but the zombie comes out when it breaks.
@dataclass(eq=False)
class FrozenZombie(Grave):
    health: float = ICE_HEALTH
    zombie: str = "basic"

# What it does is in simulation/elements/dinosaurs.py
@dataclass(eq=False)
class Dinosaur:
    kind: str       # One of DINOSAURS
    row: int
    x: float        # The middle of its body
    goal: float     # Where it walks to
    uses: int       # How many times it still does something before it leaves
    charmed: bool = False   # Whether it is on our side
    timer: int = 0  # Ticks until it can do something again
    idle: int = 0   # Ticks since it did something
    waited: int = 0 # For a Stegosaurus: how long zombies have been on its tail, and which ones
    caught: list = field(default_factory=list)
    leaving: bool = False
    came_from: float | None = None  # Where it was a tick ago, to draw what is in between

# What holds a plant, so that it can't do anything. Our plants can break it, and zombies have to get through it first.
@dataclass(eq=False)
class Ice(Obstacle):
    health: float = ICE_HEALTH
    kind: str = "ice"   # Only heat for "ice" melts it. Zombies can also bring other kinds.

# A force field that Infi-nut makes with plant food. It stands on the right edge of its column, in all rows.
@dataclass(eq=False)
class Field:
    health: float
    most: float         # Its health when it was new
    blow: float         # What one blow of a Gargantuar takes from it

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

# What can lie on a tile, next to a plant
GROUND = ("gold", "sap", "lava", "fallen", "scorched", "fissure")
# Water washes these away
LIQUIDS = ("sap", "lava", "fissure")

# Something that lies on a tile. "fallen" is where a plant was defeated, which only matters to Intensive Carrot. "scorched" is
# where a zombie burned the ground, so that nothing can be planted there for a while.
@dataclass(eq=False)
class Patch:
    kind: str       # One of GROUND
    row: int
    col: int
    type: int       # The plant that made it, or the plant that fell
    ticks: int | None       # Ticks until it is gone, or None if it stays
    blocks: bool = False    # Whether nothing can be planted on it
    timer: int = 0          # For its rules, such as the ticks until gold makes sun again

# A special tile, such as a plank. It belongs to the lawn, and never goes away by itself.
@dataclass(eq=False)
class Tile:
    kind: str       # One of TILES
    row: int
    col: int
    ready_at: int = 0   # The tick it can do something again, for tiles that do something

# Something that is only shown for a moment, such as an explosion. It has done its work already.
@dataclass(eq=False)
class Effect:
    kind: str       # Which drawing it is, one of EFFECTS in renderer.py
    x: float        # Left edge and top edge, in cells
    y: float
    width: float    # Lightning goes from (x, y) to (x + width, y + height), so these can be negative
    height: float
    ticks: int      # Ticks until it is gone
    total: int      # Ticks it is shown in all
    type: int | None = None # The plant it comes from, for drawings that show what that plant shoots

@dataclass(eq=False)
class Mower:
    row: int
    x: float = -MOWER_WIDTH # Left edge
    moving: bool = False
