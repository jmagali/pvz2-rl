"""The environment the AI trains in: what it sees, which moves it has and what it is rewarded for."""
import math
import gymnasium as gym
from gymnasium import spaces
import numpy as np
from simulation.challenges import CHALLENGES, NUMBERS
from simulation.game import CHOOSING, Game, LOST, PLANNING, PLAYING, WON, load_attributes
from simulation.attributes import LEVEL_WORLDS, SHARED
from simulation.levels import JAMS
from simulation.pieces import BELT_SIZE, DINOSAURS, FROST_STAGES, FrozenZombie, GRAVE_HEALTH, GROUND, ICE_HEALTH, MAX_PLANT_FOOD, TICKS_PER_SECOND, TILES, to_ticks

# Game time that passes in each step, in ticks (0.5 seconds)
TICKS_PER_STEP = TICKS_PER_SECOND // 2

# Observations are divided by these, so that they end up between 0 and 1
MAX_SUN = 1000
MAX_ZOMBIE_HEALTH = 5400    # The strongest one, a Jurassic Gargantuar
MAX_ZOMBIE_SPEED = 2        # In cells per second
MAX_SKY_SUN = 10            # Sun that falls from the sky per second

# The AI sees health in this many steps, such as 1/3, 2/3 and 1. The real game has no numbers for it, only a few drawings that
# look more and more broken. That some things have more or fewer of those is left out.
HEALTH_STAGES = 3

# A level is cut off after this many steps (10 minutes of game time)
MAX_STEPS = 1200

# How much a reward one step later is worth. 0.995 makes rewards about 100 game seconds away still matter.
# Training uses it too. Both have to match, or the threat below changes which strategy is best.
DISCOUNT = 0.995

# How strongly the reward reacts to zombies getting closer to the house
THREAT_WEIGHT = 1.0

# Whether the AI may dig up plants. Some runs learned to dig up everything, so it can only do this to make room for another
# plant: see diggable. The moves still exist without this, so that saved models keep working.
AI_CAN_DIG = True

# The moves that a cell has next to placing each plant: removing one, firing the one that stands there, hitting the cell with
# a plant that needs a target, plant food, and moving a minecart
EXTRA_CHOICES = 5

# The action that does nothing
WAIT = 0

# The share of its health that something seems to have left. It is rounded up, so what still stands is never 0.
def seen_health(health, most):
    return min(max(math.ceil(health / most * HEALTH_STAGES), 0) / HEALTH_STAGES, 1)

class training_environemnt(gym.Env):
    def __init__(self, rows: int = 5, cols: int = 9, level: str = "level_1"):
        super().__init__()
        # A name from levels.json, a world for random levels in it, one of CHALLENGES for only that kind of special level, or
        # RANDOM_LEVEL for random levels that go from world to world
        self.level = level
        # Which one of LEVEL_WORLDS the next random level is in
        self.next_world = 0
        
        # Constants
        self.rows = rows
        self.cols = cols
        
        self.number_of_plants = len(load_attributes("plants"))
        # The zombies that levels are made of. The others only come out of something, such as imps and barrels.
        waves_have = [name for name, stats in load_attributes("zombies").items() if stats["world"] == SHARED or stats["share"] > 0 or stats["ambush"]]
        self.zombie_numbers = {name: i for i, name in enumerate(waves_have)}
        
        def box(*shape):
            return spaces.Box(low=0.0, high=1.0, shape=shape, dtype=np.float32)
        
        self.observation_space = spaces.Dict({
            "sun": box(1),
            # How much plant food there is, as a share of the most
            "plant_food": box(1),
            # Both have one number for each plant that exists, whether it was brought along or not. With a conveyor belt, the
            # first one says what is on the belt right now.
            "chosen": box(self.number_of_plants),
            "seed_recharge": box(self.number_of_plants),
            "plant_position_grid": box(self.rows, self.cols, self.number_of_plants),
            "plant_health_grid": box(self.rows, self.cols),
            # Plants that can't do their work yet, such as sleeping Spring Beans and mines that aren't armed
            "plant_asleep_grid": box(self.rows, self.cols),
            # How many of their heads, leaves or charges plants have, for plants with more than one
            "plant_count_grid": box(self.rows, self.cols),
            # Whether plant food made it stronger, and roughly how much is left of the armor it gave
            "plant_boost_grid": box(self.rows, self.cols),
            # What lies on each tile, in the order of GROUND
            "ground_grid": box(self.rows, self.cols, len(GROUND)),
            # Which special tile it is, in the order of TILES
            "tile_grid": box(self.rows, self.cols, len(TILES)),
            # Endangered plants, and the tiles to the right of the line of flowers that zombies must not touch
            "endangered_grid": box(self.rows, self.cols),
            "flower_grid": box(self.rows, self.cols),
            "grave_health_grid": box(self.rows, self.cols),
            # Graves that leave sun or plant food
            "grave_sun_grid": box(self.rows, self.cols),
            "grave_food_grid": box(self.rows, self.cols),
            # How far plants are frozen, in stages up to 1 for one that is stuck in ice, and the health of that ice
            "plant_frost_grid": box(self.rows, self.cols),
            "ice_health_grid": box(self.rows, self.cols),
            # Tiles that are under water now, and all the tiles that the tide can reach
            "water_grid": box(self.rows, self.cols),
            "tide_grid": box(self.rows, self.cols),
            # Total health of the zombies in each cell, each rounded to HEALTH_STAGES. This is the square root of their share of MAX_ZOMBIE_HEALTH, so that the
            # difference between weak ones can be seen as well.
            "zombie_health_grid": box(self.rows, self.cols),
            "zombie_eating_grid": box(self.rows, self.cols),
            # Zombies that can't move because of ice, a stun or still rising from a grave, and zombies at half speed
            "zombie_held_grid": box(self.rows, self.cols),
            "zombie_slowed_grid": box(self.rows, self.cols),
            # How fast the fastest one in the cell is
            "zombie_speed_grid": box(self.rows, self.cols),
            # What the zombies there can do: fly over plants, dive below straight shots, stop or send back shots, and do something
            # else to plants than eating them, such as smashing, burning or pushing. The last one is for things like barrels.
            "zombie_flying_grid": box(self.rows, self.cols),
            "zombie_submerged_grid": box(self.rows, self.cols),
            "zombie_guard_grid": box(self.rows, self.cols),
            "zombie_crush_grid": box(self.rows, self.cols),
            "zombie_thing_grid": box(self.rows, self.cols),
            # Zombies that leave plant food when they die
            "zombie_food_grid": box(self.rows, self.cols),
            # Which dinosaur is there, in the order of DINOSAURS, and whether Perfume-shroom charmed it
            "dinosaur_grid": box(self.rows, self.cols, len(DINOSAURS)),
            "dinosaur_charmed_grid": box(self.rows, self.cols),
            # Total health of the zombies that fight on our side
            "ally_health_grid": box(self.rows, self.cols),
            # How far the closest zombie in each row is from the house, 1 if there is none
            "zombie_front": box(self.rows),
            # 1 for each row that still has its lawn mower waiting
            "mowers": box(self.rows),
            # 1 for each row that a cold wind is about to hit
            "windy_rows": box(self.rows),
            # Whether the game announces an ambush, which brings zombies to other places than the right edge
            "ambush": box(1),
            # 1 for each kind of zombie that comes in this level, which helps to choose plants. The game shows a person those too
            # before the level starts, but not how many there will be.
            "zombies_coming": box(len(self.zombie_numbers)),
            # What the bar below the lawn shows a person: how far the level is, whether the next wave has a flag, and how much
            # further the bar has to go to the next flag, or 1 without one. It sees no times, because the screen shows none.
            "level_progress": box(1),
            "next_wave_flag": box(1),
            "next_flag": box(1),
            "sky_sun": box(1),
            # Which world the level is in, and which music is playing in Neon Mixtape Tour
            "world": box(len(LEVEL_WORLDS)),
            "jam": box(len(JAMS)),
            "night": box(1),
            # Whether it is a level with cold winds
            "cold": box(1),
            "choosing": box(1),
            # What makes it a special level, in the order of CHALLENGES. The screen says so, and also shows its numbers, such as
            # how many plants can still be lost. The files in simulation/challenges explain what they are for each kind.
            "challenges": box(len(CHALLENGES)),
            "challenge_numbers": box(len(CHALLENGES), NUMBERS),
            # Whether time stands still because the zombies of a Last Stand wait for the player
            "planning": box(1)
        })
        
        # 0 waits. After that, each cell has one action to remove its plant, one for each plant to place, one to fire a plant such as
        # Coconut Cannon there, one to aim a Banana Launcher at it, one for plant food, and one to move the minecart of its rail there.
        # The next ones each choose a plant to bring, and only work before the level starts. Then there is one for
        # each row to send off its lawn mower. The last one sends for the zombies in a Last Stand, once the first plants stand.
        # A single list lets action_masks rule out an exact move, such as one plant in one cell.
        self.choices = self.number_of_plants + EXTRA_CHOICES
        self.first_choose_action = 1 + self.rows * self.cols * self.choices
        self.first_mower_action = self.first_choose_action + self.number_of_plants
        self.action_space = spaces.Discrete(self.first_mower_action + self.rows + 1)
    
    # Turns an action into (row, column, choice). Choice 0 removes, the last four fire the plant here, aim one at
    # this cell, give plant food and move a minecart here, and the others place plant number choice - 1.
    def decode_action(self, action):
        cell, choice = divmod(int(action) - 1, self.choices)
        row, col = divmod(cell, self.cols)
        return row, col, choice
    
    # Which actions are allowed right now
    def action_masks(self):
        game = self.game
        allowed = np.zeros((self.rows, self.cols, self.choices), dtype=bool)
        if game.status in (PLAYING, PLANNING):
            if AI_CAN_DIG:
                for row, col in self.diggable():
                    allowed[row, col, 0] = True
            self.allow_shots(allowed)
            if game.plant_food:
                allowed[:, :, -2] = [[game.can_feed(row, col) for col in range(self.cols)] for row in range(self.rows)]
            if "minecarts" in game.level:
                allowed[:, :, -1] = [[game.can_move_cart(row, col) for col in range(self.cols)] for row in range(self.rows)]
            # Most plants can go on the same tiles, so those are only worked out once
            tiles = {}
            for plant in set(game.chosen if game.belt is None else game.belt):
                if game.is_ready(plant):
                    stats = game.plant_types[plant]
                    kind = stats["fits"], stats["swims"], stats["on_land"], stats["on_pad"], stats["on_cart"]
                    if kind not in tiles:
                        tiles[kind] = game.tiles_for(plant)
                    allowed[:, :, plant + 1] = tiles[kind]
        
        choose = np.zeros(self.number_of_plants, dtype=bool)
        if game.status == CHOOSING:
            # The AI always fills every slot, so it never has to put a plant back
            choose[:] = [game.allows(plant) for plant in range(self.number_of_plants)]
            choose[game.chosen] = False
        # Sending off a mower only makes sense when there is a zombie in its row
        mow = [
            game.status == PLAYING and mower is not None and not mower.moving and bool(game.zombies_between(row, 0, self.cols))
            for row, mower in enumerate(game.mowers)
        ]
        # Waiting gets the AI nowhere while it still has to choose or plan
        return np.concatenate(([game.status not in (CHOOSING, PLANNING)], allowed.ravel(), choose, mow, [game.status == PLANNING]))
    
    # The tiles where the AI may dig up a plant: only where it can put another kind of plant right now, that stays there.
    # After that, it has to plant something before it can dig again. So it can swap plants, but not empty the lawn.
    def diggable(self):
        game = self.game
        if game.status != PLAYING or self.has_dug:
            return
        others = [
            other for other in set(game.chosen if game.belt is None else game.belt)
            if not any(game.plant_types[other][name] for name in ("fits", "single_use", "fuse_time"))
        ]
        for plant in game.plants:
            row, col = plant.row, plant.col
            if plant in game.endangered or plant.fed or game.tops[row][col]:
                continue
            # Looks at the lawn as it would be without it, because some levels limit how many plants can stand there
            game.grid[row][col] = None
            swap = any(other != plant.type and game.can_place(row, col, other) for other in others)
            game.grid[row][col] = plant
            if swap:
                yield row, col
    
    # Lets the AI fire the plants that wait for a click, but not when there is nothing to hit
    def allow_shots(self, allowed):
        game = self.game
        for plant in game.plants:
            stats = game.plant_types[plant.type]
            if not stats["manual"] or not game.can_fire(plant.row, plant.col):
                continue
            if not stats["aimed"]:
                reach = plant.row, plant.col + 0.5, self.cols
                allowed[plant.row, plant.col, -4] = bool(game.zombies_between(*reach) or game.obstacles_between(*reach))
            elif not allowed[:, :, -3].any():
                rows, behind, ahead = stats["area"]
                for row, col in np.ndindex(self.rows, self.cols):
                    allowed[row, col, -3] = bool(game.zombies_in_area(row, col, rows, behind, ahead)) or any(
                        abs(obstacle.row - row) <= rows and col - behind <= obstacle.col <= col + ahead for obstacle in game.obstacles
                    )
    
    # The first plant that is loaded and needs a target, or None
    def aimer(self):
        game = self.game
        return next((plant for plant in game.plants if game.plant_types[plant.type]["aimed"] and game.can_fire(plant.row, plant.col)), None)
    
    def get_observations(self):
        game = self.game
        obs = {name: np.zeros(space.shape, dtype=np.float32) for name, space in self.observation_space.items()}
        
        obs["sun"][0] = game.sun / MAX_SUN
        obs["plant_food"][0] = game.plant_food / MAX_PLANT_FOOD
        obs["sky_sun"][0] = game.level["sky_sun_amount"] / game.level["sky_sun_interval"] / MAX_SKY_SUN
        if game.world in LEVEL_WORLDS:
            obs["world"][LEVEL_WORLDS.index(game.world)] = 1
        if game.jam:
            obs["jam"][JAMS.index(game.jam)] = 1
        obs["night"][0] = "night" in game.level
        obs["cold"][0] = "wind" in game.level
        obs["windy_rows"][list(game.windy_rows)] = 1
        obs["ambush"][0] = game.ambush is not None
        obs["choosing"][0] = game.status == CHOOSING
        obs["chosen"][game.chosen if game.belt is None else game.belt] = 1
        obs["planning"][0] = game.status == PLANNING
        for i, (name, rules) in enumerate(CHALLENGES.items()):
            if name in game.level:
                obs["challenges"][i] = 1
                if rules["numbers"]:
                    numbers = rules["numbers"](game)
                    obs["challenge_numbers"][i, :len(numbers)] = numbers
        for plant in game.endangered:
            obs["endangered_grid"][plant.row, plant.col] = 1
        if "flowers" in game.level:
            obs["flower_grid"][:, game.level["flowers"]] = 1
        obs["mowers"][:] = [mower is not None and not mower.moving for mower in game.mowers]
        for spawn in game.spawns:
            obs["zombies_coming"][self.zombie_numbers[spawn["zombie"]]] = 1
        # A person doesn't see the bar yet while choosing
        if game.status != CHOOSING:
            come, waves, progress = game.waves_come, game.waves, game.progress
            obs["level_progress"][0] = progress
            obs["next_wave_flag"][0] = come < len(waves) and waves[come]["flag"]
            obs["next_flag"][0] = next(((i + 1) / len(waves) - progress for i in range(come, len(waves)) if waves[i]["flag"]), 1)
        for i, stats in enumerate(game.plant_types):
            obs["seed_recharge"][i] = game.recharge[i] / max(to_ticks(stats["seed_recharge_time"]), 1)
        
        # A tile can have a Lily Pad with a plant on it, or a plant in ice with a Hot Potato on it. The other grids are then
        # about the plant, because it comes last.
        for plant in game.lily_pads + game.hot_potatoes + game.plants:
            obs["plant_position_grid"][plant.row, plant.col, plant.type] = 1
            obs["plant_health_grid"][plant.row, plant.col] = seen_health(plant.health, plant.max_health)
            obs["plant_asleep_grid"][plant.row, plant.col] = game.is_asleep(plant) or (plant.timer > 0 and game.plant_types[plant.type]["manual"])
            obs["plant_frost_grid"][plant.row, plant.col] = 1 if game.is_frozen(plant) else plant.frost / FROST_STAGES
            if plant.fed or plant.boosted:
                obs["plant_boost_grid"][plant.row, plant.col] = 1
            elif plant.armor:
                obs["plant_boost_grid"][plant.row, plant.col] = seen_health(plant.armor, game.plant_types[plant.type]["plant_food"]["armor"])
            most = game.plant_types[plant.type]["max_count"]
            if most > 1:
                obs["plant_count_grid"][plant.row, plant.col] = plant.count / most
        
        # A force field covers the whole column that it is in front of
        for col, field in game.fields.items():
            obs["plant_boost_grid"][:, col] = np.maximum(obs["plant_boost_grid"][:, col], seen_health(field.health, field.most))
        for kind, row, col in game.ground:
            obs["ground_grid"][row, col, GROUND.index(kind)] = 1
        for (row, col), tile in game.tiles.items():
            obs["tile_grid"][row, col, TILES.index(tile.kind)] = 1
        for (row, col), grave in game.graves.items():
            # A zombie in ice looks like ice
            if isinstance(grave, FrozenZombie):
                obs["ice_health_grid"][row, col] = seen_health(grave.health, ICE_HEALTH)
                continue
            obs["grave_health_grid"][row, col] = seen_health(grave.health, GRAVE_HEALTH)
            if grave.gift:
                obs[f"grave_{grave.gift}_grid"][row, col] = 1
        for (row, col), ice in game.ice.items():
            obs["ice_health_grid"][row, col] = seen_health(ice.health, ICE_HEALTH)
        obs["water_grid"][:, self.cols - game.tide:] = 1
        obs["tide_grid"][:, self.cols - game.tide_line:] = 1
        
        obs["zombie_front"][:] = 1
        speeds = obs["zombie_speed_grid"]
        for zombie in game.zombies:
            col, stats = min(max(int(zombie.x), 0), self.cols - 1), game.zombie_types[zombie.name]
            obs["zombie_health_grid"][zombie.row, col] += seen_health(zombie.health, stats["max_health"]) * stats["max_health"] / MAX_ZOMBIE_HEALTH
            speeds[zombie.row, col] = max(speeds[zombie.row, col], game.speed_of(zombie) / MAX_ZOMBIE_SPEED)
            for name, has_it in (
                ("flying", zombie.flying or zombie.flight), ("submerged", zombie.submerged), ("thing", stats["thing"]), ("food", zombie.food),
                ("guard", stats["struck"] or stats["covers"] or zombie.shielded), ("crush", stats["smash"] or stats["meets"] or zombie.load)
            ):
                if has_it:
                    obs[f"zombie_{name}_grid"][zombie.row, col] = 1
            if zombie.eating:
                obs["zombie_eating_grid"][zombie.row, col] = 1
            if zombie.frozen or zombie.stunned or zombie.rising:
                obs["zombie_held_grid"][zombie.row, col] = 1
            if zombie.chilled or zombie.slowed:
                obs["zombie_slowed_grid"][zombie.row, col] = 1
            if not stats["thing"]:
                obs["zombie_front"][zombie.row] = min(obs["zombie_front"][zombie.row], zombie.x / self.cols)
        
        for dinosaur in game.dinosaurs:
            col = min(max(int(dinosaur.x), 0), self.cols - 1)
            obs["dinosaur_grid"][dinosaur.row, col, DINOSAURS.index(dinosaur.kind)] = 1
            obs["dinosaur_charmed_grid"][dinosaur.row, col] = dinosaur.charmed
        for ally in game.allies:
            col = min(max(int(ally.x), 0), self.cols - 1)
            most = game.zombie_types[ally.name]["max_health"]
            obs["ally_health_grid"][ally.row, col] += seen_health(ally.health, most) * most / MAX_ZOMBIE_HEALTH
        for name in ("zombie_health_grid", "ally_health_grid"):
            np.sqrt(np.maximum(obs[name], 0), out=obs[name])
        
        return {name: np.clip(values, 0, 1) for name, values in obs.items()}
    
    # How much danger the zombies on the lawn are: their share of the level's health, counted more the closer they are.
    # Nothing is left to fear once the level is over.
    def threat(self):
        if self.game.status != PLAYING:
            return 0.0
        return sum(zombie.health * (1 - zombie.x / self.cols) for zombie in self.game.zombies) / self.level_health
    
    # Sets up a fresh environment. Random levels go through the worlds in order, and a seed also decides where to start. So seeds
    # that follow each other, like the ones of the tests, have the same number of levels from every world.
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        if seed is not None:
            self.next_world = seed % len(LEVEL_WORLDS)
        self.game = Game(self.rows, self.cols, self.np_random, self.level, LEVEL_WORLDS[self.next_world])
        self.next_world = (self.next_world + 1) % len(LEVEL_WORLDS)
        # Some levels leave nothing to choose
        if len(self.game.chosen) >= self.game.slots:
            self.game.start()
        self.steps = 0
        # Whether the AI dug up a plant and hasn't planted anything since
        self.has_dug = False
        self.level_health = self.game.zombie_health_left
        return self.get_observations(), {}
    
    # A step has three parts, so that the window can draw the game between ticks: start_step, the ticks, finish_step
    def step(self, action):
        self.start_step(action)
        for _ in range(TICKS_PER_STEP):
            self.game.tick()
        return self.finish_step()
    
    # Makes the move. One that isn't allowed does nothing, but game time still passes.
    def start_step(self, action):
        if action == self.action_space.n - 1:
            self.game.send_zombies()
        elif action >= self.first_mower_action:
            self.game.release_mower(int(action) - self.first_mower_action)
        elif action >= self.first_choose_action:
            plant_type = int(action) - self.first_choose_action
            if self.game.status == CHOOSING and plant_type not in self.game.chosen:
                # No game time passes until every slot is filled
                if self.game.choose(plant_type) and len(self.game.chosen) == self.game.slots:
                    self.game.start()
        elif action != WAIT:
            row, col, choice = self.decode_action(action)
            if choice == self.choices - 1:
                self.game.move_cart(row, col)
            elif choice == self.choices - 2:
                self.game.feed(row, col)
            elif choice == self.choices - 3:
                plant = self.aimer()
                if plant:
                    self.game.fire(plant.row, plant.col, (row, col))
            elif choice == self.choices - 4:
                self.game.fire(row, col)
            elif choice > 0:
                if self.game.place(row, col, choice - 1):
                    self.has_dug = False
            elif self.game.remove(row, col):
                self.has_dug = True
        
        self.health_before = self.game.zombie_health_left
        self.threat_before = self.threat()
    
    # Works out the reward and what the AI sees next
    def finish_step(self):
        if self.game.status not in (CHOOSING, PLANNING):
            self.steps += 1
        
        # Damaging every zombie in the level adds up to 1, and winning or losing adds or takes away 1
        reward = (self.health_before - self.game.zombie_health_left) / self.level_health
        # Zombies walking closer costs reward, and killing them gives it back. Holding them in place costs nothing.
        # What is taken away and given back cancels out over a level, so this only gives earlier feedback.
        reward += THREAT_WEIGHT * (self.threat_before - DISCOUNT * self.threat())
        terminated = self.game.status in (WON, LOST)
        if terminated:
            reward += 1 if self.game.status == WON else -1
        truncated = not terminated and self.steps >= MAX_STEPS
        
        info = {"status": self.game.status, "seconds": self.game.seconds}
        return self.get_observations(), float(reward), terminated, truncated, info
