import gymnasium as gym
from gymnasium import spaces
import numpy as np
import pygame
import renderer

class training_environemnt(gym.Env):
    metadata = {'render_modes': ['human', 'rgb_array'], 'render_fps': 2 }
    
    def __init__(self, rows: int = 5, cols: int = 9, size: int = 128, render_mode: str = None):
        super().__init__()
        self.render_mode = render_mode
        
        # Constants
        self.rows = rows
        self.cols = cols
        self.size = size
        self.window_size = (self.cols * self.size, self.rows * self.size)
        
        # TODO: Up to 7 when more plants are added
        self.seed_slots = 3 
        # TODO: When more plants are added, this goes to n
        self.number_of_plants = 3
        
        # TODO: implement the Clock; research how the clock coincides with the simulation clock
        # TODO: This should only be initialized when the render_mode == human
        pygame.init()
        self.screen = pygame.display.set_mode(self.window_size)
        
        # TODO: Implement the following observations:
        # Sun, plant food (this can be done later)
        # Remaining lawn mowers (later)
        # Return all plant positions, plant types (and the properties: damage, reload, sell-value), and current states (how much health they have left)
        # Position of all zombines, zombie types (properties: speed, damage, movement, etc), zombie states (health); how many zombies per cell? What about position of the zombies per cell?
        
        # TODO: Implement the following max for each observation:
        # Max sun (1000?), max plant food (10?)
        # Max lawn movers (5)
        # Max plants?? Not sure how I'll implement plants yet. Maybe return the grid? Cant it see that? Plants are just represented as numbers rn. Maybe I can make a new plant class
        # Max zombies? Maybe 100, usually the game doesn't get to that much
        
        # TODO: Implement the following actions:
        # DO nothing
        # Place a plant
        # Remove a plant
        # Place plant food (much later problem; implementing plant food effects would be difficult)
        # Release lawn mowers on a lane (much later problem)
        # Collect sun? (Does the simulation need this? I could just increment the sun counter for the sun dropping and for each sun producer)
        
        # TODO: Complete these lines; observation_space/action_space is a description of the observations/actions the agent can take in
        # Should actions be a box or discrete? I guess I can pair discrete values 
        self.observation_space = spaces.Dict({
            "sun": spaces.Box(low=0.0, high=1.0, shape=(1,), dtype=np.float32), 
            "seed_recharge": spaces.Box(low=0.0, high=1.0, shape=(self.seed_slots,), dtype=np.float32),
            "plant_position_grid": spaces.Box(low=0.0, high=1.0, shape=(self.rows, self.cols, self.number_of_plants), dtype=np.float32),
            "plant_health_grid": spaces.Box(low=0.0, high=1.0, shape=(self.rows, self.cols), dtype=np.float32)
        })
        
        # (row, column, plant (0 = do nothing; 1 = remove; 2 = peashooter (n -2 gets the equivalent index in the plant_position_grids plant arrays)))
        self.action_space = spaces.MultiDiscrete(np.array([self.rows, self.cols, self.number_of_plants + 2]))
        
    def get_observations(self):
        return {}
        
    # Sets up a fresh environment
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        
        # TODO: Rendering will be called in main
        if self.render_mode == "human":
            self.render()
                    
        return self.get_observations(), {}
    
    def render(self):
        match self.render_mode:
            case "human":
                renderer.human_renderer(self.screen, self.rows, self.cols, self.size)
            case "rgb_array":
                pass
    
    def step(self, action):
        # TODO: Remove event handline out of step
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        
        # If the agent performed no action
        if action[2] == 0:
            return {}, 0, False, False, {}
        
        # TODO: Perform the action
        
        # TODO: must return observations (function?), reward after action, termination, truncated, and info (for me, not agent)
        return {}, 0, False, False, {}
    
if __name__ == "__main__":
    env = training_environemnt(render_mode="human")
    obs, info = env.reset()
    training = True
    total = 0.0
    
    while training:
        # TODO: The action must be received here
        obs, reward, terminated, truncated, info = env.step(env.action_space.sample())
        
        if terminated or truncated:
            training = False
            
        # Apply the reward
        total += reward
