import argparse
import gymnasium as gym
from gymnasium import spaces
import numpy as np
import pygame
import renderer
from controls import Controls
from game import Game, PLAYING, RANDOM_LEVEL, TICKS_PER_SECOND, WON, load_attributes, to_ticks

# Game time that passes in each step, in ticks (0.5 seconds)
TICKS_PER_STEP = TICKS_PER_SECOND // 2

# Most frames the window draws per second of real time
WINDOW_FPS = 60

# Observations are divided by these, so that they end up between 0 and 1
MAX_SUN = 1000
MAX_ZOMBIE_HEALTH = 2500

# A level is cut off after this many steps (10 minutes of game time)
MAX_STEPS = 1200

# How much a reward one step later is worth. 0.995 makes rewards about 100 game seconds away still matter.
# Training uses it too. Both have to match, or the threat below changes which strategy is best.
DISCOUNT = 0.995

# How strongly the reward reacts to zombies getting closer to the house
THREAT_WEIGHT = 1.0

# The action that does nothing
WAIT = 0

class training_environemnt(gym.Env):
    # 2 steps per second of 0.5 game seconds each, so the window plays at normal speed when speed is 1
    metadata = {'render_modes': ['human', 'rgb_array'], 'render_fps': 2 }
    
    def __init__(self, rows: int = 5, cols: int = 9, size: int = 128, render_mode: str = None, level: str = "level_1"):
        super().__init__()
        self.render_mode = render_mode
        # A name from levels.json, or RANDOM_LEVEL for a different level every game
        self.level = level
        
        # Constants
        self.rows = rows
        self.cols = cols
        self.size = size
        self.window_size = (renderer.SIDEBAR_WIDTH + self.cols * self.size, self.rows * self.size)
        
        # TODO: Up to 7 when more plants are added
        self.seed_slots = 3 
        self.number_of_plants = len(load_attributes("plants"))
        
        # Training has no window, so it can run many games at full speed
        if self.render_mode == "human":
            pygame.init()
            self.screen = pygame.display.set_mode(self.window_size)
            # Only slows the window down for watching. Game time is counted by the game itself.
            self.window_clock = pygame.time.Clock()
            self.controls = Controls()
            # How far the window has moved from the previous tick (0) to the latest one (1)
            self.tick_progress = 0.0
        
        # TODO: Later, add plant food (max 10?) and remaining lawn mowers (max 5) to the observations
        # TODO: Later, add placing plant food and releasing lawn mowers to the actions
        
        def box(*shape):
            return spaces.Box(low=0.0, high=1.0, shape=shape, dtype=np.float32)
        
        self.observation_space = spaces.Dict({
            "sun": box(1),
            "seed_recharge": box(self.seed_slots),
            "plant_position_grid": box(self.rows, self.cols, self.number_of_plants),
            "plant_health_grid": box(self.rows, self.cols),
            # Total health of the zombies in each cell
            "zombie_health_grid": box(self.rows, self.cols),
            "zombie_eating_grid": box(self.rows, self.cols),
            # How far the closest zombie in each row is from the house, 1 if there is none
            "zombie_front": box(self.rows),
            "game_time": box(1)
        })
        
        # 0 waits. After that, each cell has one action to remove its plant, then one for each plant to place.
        # A single list lets action_masks rule out an exact move, such as one plant in one cell.
        self.choices = self.number_of_plants + 1
        self.action_space = spaces.Discrete(1 + self.rows * self.cols * self.choices)
    
    # Turns an action into (row, column, choice). Choice 0 removes, and 1 or more places plant number choice - 1.
    def decode_action(self, action):
        cell, choice = divmod(int(action) - 1, self.choices)
        row, col = divmod(cell, self.cols)
        return row, col, choice
    
    # Which actions are allowed right now
    def action_masks(self):
        allowed = np.zeros((self.rows, self.cols, self.choices), dtype=bool)
        if self.game.status == PLAYING:
            occupied = np.array([[plant is not None for plant in row] for row in self.game.grid])
            ready = np.array([self.game.is_ready(plant) for plant in range(self.number_of_plants)])
            allowed[:, :, 0] = occupied
            allowed[:, :, 1:] = ~occupied[:, :, None] & ready
        return np.concatenate(([True], allowed.ravel()))
    
    def get_observations(self):
        game = self.game
        obs = {name: np.zeros(space.shape, dtype=np.float32) for name, space in self.observation_space.items()}
        
        obs["sun"][0] = game.sun / MAX_SUN
        obs["game_time"][0] = game.ticks / to_ticks(game.spawns[-1]["time"])
        for i, stats in enumerate(game.plant_types):
            obs["seed_recharge"][i] = game.recharge[i] / max(to_ticks(stats["seed_recharge_time"]), 1)
        
        for plant in game.plants:
            obs["plant_position_grid"][plant.row, plant.col, plant.type] = 1
            obs["plant_health_grid"][plant.row, plant.col] = plant.health / game.plant_types[plant.type]["max_health"]
        
        obs["zombie_front"][:] = 1
        for zombie in game.zombies:
            col = min(max(int(zombie.x), 0), self.cols - 1)
            obs["zombie_health_grid"][zombie.row, col] += zombie.health / MAX_ZOMBIE_HEALTH
            if zombie.eating:
                obs["zombie_eating_grid"][zombie.row, col] = 1
            obs["zombie_front"][zombie.row] = min(obs["zombie_front"][zombie.row], zombie.x / self.cols)
        
        return {name: np.clip(values, 0, 1) for name, values in obs.items()}
    
    def new_game(self):
        self.game = Game(self.rows, self.cols, self.np_random, self.level)
        self.steps = 0
        self.level_health = self.game.zombie_health_left
        
        if self.render_mode != "human":
            return
        # When the AI last removed a plant from each cell, so the window can point it out
        self.removed = {}
        # Real time spent watching this level, to compare with the game time. Stops when the level is over.
        self.real_seconds = 0.0
        self.window_clock.tick()
    
    # How much danger the zombies on the lawn are: their share of the level's health, counted more the closer they are.
    # Nothing is left to fear once the level is over.
    def threat(self):
        if self.game.status != PLAYING:
            return 0.0
        return sum(zombie.health * (1 - zombie.x / self.cols) for zombie in self.game.zombies) / self.level_health
    
    # Sets up a fresh environment
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        self.new_game()
        
        # TODO: Rendering will be called in main
        if self.render_mode == "human":
            self.render()
                    
        return self.get_observations(), {}
    
    def render(self):
        match self.render_mode:
            case "human":
                renderer.human_renderer(self.screen, self.game, self.size, self.controls, self.removed, self.real_seconds)
            case "rgb_array":
                pass
    
    # Draws the in-between frames that lead up to the latest tick
    def animate_tick(self):
        while self.tick_progress < 1:
            renderer.human_renderer(self.screen, self.game, self.size, self.controls, self.removed, self.real_seconds, self.tick_progress)
            milliseconds = self.window_clock.tick(WINDOW_FPS)
            if self.game.status == PLAYING:
                self.real_seconds += milliseconds / 1000
            self.handle_events()
            # Limited to 100 ms, so the game doesn't jump ahead after a pause
            milliseconds = min(milliseconds, 100)
            self.tick_progress += milliseconds / 1000 * TICKS_PER_SECOND * self.controls.speed
        # Time left over counts towards the next tick, which keeps the speed accurate
        self.tick_progress -= 1
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            elif self.controls.handle(event, self.screen, self.game, self.size):
                self.new_game()
    
    def step(self, action):
        # TODO: Remove event handline out of step
        if self.render_mode == "human":
            self.handle_events()
        
        # A move that isn't allowed does nothing, but game time still passes
        if action != WAIT:
            row, col, choice = self.decode_action(action)
            if choice > 0:
                self.game.place(row, col, choice - 1)
            elif self.game.remove(row, col) and self.render_mode == "human":
                self.removed[row, col] = pygame.time.get_ticks()
        
        health_before = self.game.zombie_health_left
        threat_before = self.threat()
        for _ in range(TICKS_PER_STEP):
            self.game.tick()
            if self.render_mode == "human":
                self.animate_tick()
        self.steps += 1
        
        # Damaging every zombie in the level adds up to 1, and winning or losing adds or takes away 1
        reward = (health_before - self.game.zombie_health_left) / self.level_health
        # Zombies walking closer costs reward, and killing them gives it back. Holding them in place costs nothing.
        # What is taken away and given back cancels out over a level, so this only gives earlier feedback.
        reward += THREAT_WEIGHT * (threat_before - DISCOUNT * self.threat())
        terminated = self.game.status != PLAYING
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
    from runs import find_run, load_model, ranked_runs, read_run
    if name:
        path = find_run(name)
        run = read_run(path)
    else:
        runs = ranked_runs()
        if not runs:
            print("No trained model yet, so playing random moves. Train one with: python ppo.py")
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
    
    env = training_environemnt(render_mode="human", level=args.level)
    player = load_player(env, args.random, args.model)
    obs, info = env.reset()
    
    # Runs until the window is closed. The result stays on screen until someone starts a new level.
    while True:
        # A person's moves happen as soon as they click, so the step itself does nothing
        action = WAIT if env.controls.playing else player(obs)
        obs, reward, terminated, truncated, info = env.step(action)
