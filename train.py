import argparse
import gymnasium as gym
from gymnasium import spaces
import numpy as np
from game import CHOOSING, Game, LOST, PLAYING, RANDOM_LEVEL, WON, load_attributes
from pieces import TICKS_PER_SECOND, to_ticks

# Game time that passes in each step, in ticks (0.5 seconds)
TICKS_PER_STEP = TICKS_PER_SECOND // 2

# Observations are divided by these, so that they end up between 0 and 1
MAX_SUN = 1000
MAX_ZOMBIE_HEALTH = 2500
MAX_WAITING = 80            # Zombies of one type that still have to spawn
MAX_SKY_SUN = 10            # Sun that falls from the sky per second

# A level is cut off after this many steps (10 minutes of game time)
MAX_STEPS = 1200

# How much a reward one step later is worth. 0.995 makes rewards about 100 game seconds away still matter.
# Training uses it too. Both have to match, or the threat below changes which strategy is best.
DISCOUNT = 0.995

# How strongly the reward reacts to zombies getting closer to the house
THREAT_WEIGHT = 1.0

# Whether the AI may dig up plants. It rarely needs to, and some runs learned to dig up everything.
# The moves still exist, so that saved models keep working. People can always use the shovel in the window.
AI_CAN_DIG = False

# The action that does nothing
WAIT = 0

class training_environemnt(gym.Env):
    def __init__(self, rows: int = 5, cols: int = 9, level: str = "level_1"):
        super().__init__()
        # A name from levels.json, or RANDOM_LEVEL for a different level every game
        self.level = level
        
        # Constants
        self.rows = rows
        self.cols = cols
        
        self.number_of_plants = len(load_attributes("plants"))
        # Plants that have to be clicked to shoot, which the AI has no move for
        self.manual_plants = [i for i, stats in enumerate(load_attributes("plants").values()) if stats.get("manual")]
        self.zombie_numbers = {name: i for i, name in enumerate(load_attributes("zombies"))}
        
        # TODO: Later, add plant food (max 10?) to the observations
        # TODO: Later, add placing plant food and releasing lawn mowers to the actions, and firing the Coconut Cannon
        
        def box(*shape):
            return spaces.Box(low=0.0, high=1.0, shape=shape, dtype=np.float32)
        
        self.observation_space = spaces.Dict({
            "sun": box(1),
            # Both have one number for each plant that exists, whether it was brought along or not
            "chosen": box(self.number_of_plants),
            "seed_recharge": box(self.number_of_plants),
            "plant_position_grid": box(self.rows, self.cols, self.number_of_plants),
            "plant_health_grid": box(self.rows, self.cols),
            # Plants that can't do their work yet, such as sleeping Spring Beans and mines that aren't armed
            "plant_asleep_grid": box(self.rows, self.cols),
            # How many of their heads, leaves or charges plants have, for plants with more than one
            "plant_count_grid": box(self.rows, self.cols),
            # Total health of the zombies in each cell
            "zombie_health_grid": box(self.rows, self.cols),
            "zombie_eating_grid": box(self.rows, self.cols),
            # Zombies that can't move because of ice or a stun, and zombies at half speed
            "zombie_held_grid": box(self.rows, self.cols),
            "zombie_slowed_grid": box(self.rows, self.cols),
            # Total health of the zombies that fight on our side
            "ally_health_grid": box(self.rows, self.cols),
            # How far the closest zombie in each row is from the house, 1 if there is none
            "zombie_front": box(self.rows),
            # 1 for each row that still has its lawn mower waiting
            "mowers": box(self.rows),
            # How many zombies of each type still have to spawn, which also helps to choose plants
            "zombies_waiting": box(len(load_attributes("zombies"))),
            "sky_sun": box(1),
            "choosing": box(1),
            "game_time": box(1)
        })
        
        # 0 waits. After that, each cell has one action to remove its plant, then one for each plant to place.
        # The last ones each choose a plant to bring, and only work before the level starts.
        # A single list lets action_masks rule out an exact move, such as one plant in one cell.
        self.choices = self.number_of_plants + 1
        self.first_choose_action = 1 + self.rows * self.cols * self.choices
        self.action_space = spaces.Discrete(self.first_choose_action + self.number_of_plants)
    
    # Turns an action into (row, column, choice). Choice 0 removes, and 1 or more places plant number choice - 1.
    def decode_action(self, action):
        cell, choice = divmod(int(action) - 1, self.choices)
        row, col = divmod(cell, self.cols)
        return row, col, choice
    
    # Which actions are allowed right now
    def action_masks(self):
        game = self.game
        allowed = np.zeros((self.rows, self.cols, self.choices), dtype=bool)
        if game.status == PLAYING:
            if AI_CAN_DIG:
                allowed[:, :, 0] = [[plant is not None for plant in row] for row in game.grid]
            # Most plants can go on the same tiles, so those are only worked out once
            free = [[game.is_free(row, col) for col in range(self.cols)] for row in range(self.rows)]
            for plant in game.chosen:
                if game.is_ready(plant):
                    allowed[:, :, plant + 1] = game.tiles_for(plant) if game.plant_types[plant]["fits"] else free
        
        choose = np.zeros(self.number_of_plants, dtype=bool)
        if game.status == CHOOSING:
            # The AI always fills every slot, so it never has to put a plant back
            choose[:] = [game.allows(plant) for plant in range(self.number_of_plants)]
            choose[game.chosen] = False
            choose[self.manual_plants] = False
        # Waiting gets the AI nowhere while it still has to choose
        return np.concatenate(([game.status != CHOOSING], allowed.ravel(), choose))
    
    def get_observations(self):
        game = self.game
        obs = {name: np.zeros(space.shape, dtype=np.float32) for name, space in self.observation_space.items()}
        
        obs["sun"][0] = game.sun / MAX_SUN
        obs["game_time"][0] = game.ticks / to_ticks(game.spawns[-1]["time"])
        obs["sky_sun"][0] = game.level["sky_sun_amount"] / game.level["sky_sun_interval"] / MAX_SKY_SUN
        obs["choosing"][0] = game.status == CHOOSING
        obs["chosen"][game.chosen] = 1
        obs["mowers"][:] = [mower is not None and not mower.moving for mower in game.mowers]
        for spawn in game.spawns[game.next_spawn:]:
            obs["zombies_waiting"][self.zombie_numbers[spawn["zombie"]]] += 1 / MAX_WAITING
        for i, stats in enumerate(game.plant_types):
            obs["seed_recharge"][i] = game.recharge[i] / max(to_ticks(stats["seed_recharge_time"]), 1)
        
        for plant in game.plants:
            obs["plant_position_grid"][plant.row, plant.col, plant.type] = 1
            obs["plant_health_grid"][plant.row, plant.col] = plant.health / plant.max_health
            obs["plant_asleep_grid"][plant.row, plant.col] = game.is_asleep(plant)
            most = game.plant_types[plant.type]["max_count"]
            if most > 1:
                obs["plant_count_grid"][plant.row, plant.col] = plant.count / most
        
        obs["zombie_front"][:] = 1
        for zombie in game.zombies:
            col = min(max(int(zombie.x), 0), self.cols - 1)
            obs["zombie_health_grid"][zombie.row, col] += zombie.health / MAX_ZOMBIE_HEALTH
            if zombie.eating:
                obs["zombie_eating_grid"][zombie.row, col] = 1
            if zombie.frozen or zombie.stunned:
                obs["zombie_held_grid"][zombie.row, col] = 1
            if zombie.chilled or zombie.slowed:
                obs["zombie_slowed_grid"][zombie.row, col] = 1
            obs["zombie_front"][zombie.row] = min(obs["zombie_front"][zombie.row], zombie.x / self.cols)
        
        for ally in game.allies:
            col = min(max(int(ally.x), 0), self.cols - 1)
            obs["ally_health_grid"][ally.row, col] += ally.health / MAX_ZOMBIE_HEALTH
        
        return {name: np.clip(values, 0, 1) for name, values in obs.items()}
    
    # How much danger the zombies on the lawn are: their share of the level's health, counted more the closer they are.
    # Nothing is left to fear once the level is over.
    def threat(self):
        if self.game.status != PLAYING:
            return 0.0
        return sum(zombie.health * (1 - zombie.x / self.cols) for zombie in self.game.zombies) / self.level_health
    
    # Sets up a fresh environment
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.game = Game(self.rows, self.cols, self.np_random, self.level)
        self.steps = 0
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
        if action >= self.first_choose_action:
            plant_type = int(action) - self.first_choose_action
            if self.game.status == CHOOSING and plant_type not in self.game.chosen + self.manual_plants:
                # No game time passes until every slot is filled
                if self.game.choose(plant_type) and len(self.game.chosen) == self.game.slots:
                    self.game.start()
        elif action != WAIT:
            row, col, choice = self.decode_action(action)
            if choice > 0:
                self.game.place(row, col, choice - 1)
            else:
                self.game.remove(row, col)
        
        self.health_before = self.game.zombie_health_left
        self.threat_before = self.threat()
    
    # Works out the reward and what the AI sees next
    def finish_step(self):
        if self.game.status != CHOOSING:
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

# Returns a function that picks an action: a trained model if there is one, otherwise random allowed moves.
# Without a name, it uses the best model on the leaderboard.
def load_player(env, use_random, name=None):
    def random_move(obs):
        return env.action_space.sample(mask=env.action_masks().astype(np.int8))
    
    if use_random:
        print("Playing random moves")
        return random_move
    
    # Imported here because it is slow, and only needed for a trained model
    import torch
    from runs import find_run, fits_game, load_model, ranked_runs, read_run
    if name:
        path = find_run(name)
        run = read_run(path)
        if not fits_game(run):
            raise SystemExit(f"{path.stem} was made for a different version of the game, so it can't play this one.")
    else:
        runs = [(path, run) for path, run in ranked_runs() if fits_game(run)]
        if not runs:
            print("No trained model for this version of the game yet, so playing random moves. Train one with: python ppo.py")
            return random_move
        path, run = runs[0]
    
    # The model only looks at one game here, which is quickest without splitting the work up
    torch.set_num_threads(1)
    print(f"Playing the trained model {path.stem}")
    model = load_model(run)
    return lambda obs: model.pick_action(obs, env.action_masks())

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Watch the AI play, or play yourself.")
    parser.add_argument("--random", action="store_true", help="play random moves instead of the trained model")
    parser.add_argument("--model", help="model to play, such as run_001 (default: the best one on the leaderboard)")
    parser.add_argument("--level", choices=[*load_attributes("levels"), RANDOM_LEVEL], default=RANDOM_LEVEL, help="level to play (default: a new random level every game)")
    args = parser.parse_args()
    
    # Imported here because training doesn't need a window
    from window import Window
    env = training_environemnt(level=args.level)
    player = load_player(env, args.random, args.model)
    window = Window(env)
    
    # Runs until the window is closed. The result stays on screen until someone starts a new level.
    while True:
        # A person's moves happen as soon as they click, so the step itself does nothing
        action = WAIT if window.controls.playing else player(env.get_observations())
        window.play_step(action)
