import gymnasium as gym
from gymnasium import spaces
import numpy as np
import pygame
import renderer

class training_environemnt(gym.Env):
    def __init__(self, rows: int = 5, cols: int = 9, size: int = 128, render_mode: str = "human"):
        super().__init__()
        metadata = {'render.modes': ['human', 'rgb_array'], 'video.frames_per_second': 2 }
        self.render_mode = render_mode
        
        #constants
        self.rows = rows
        self.cols = cols
        self.size = size
        self.window_size = (self.cols * self.size, self.rows * self.size)
        
        pygame.init()
        self.screen = pygame.display.set_mode(self.window_size)
        
    def get_observations(self):
        return np.zeros(0)
        
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)
        
        if self.render_mode == "human":
            self.render()
            
        self.step()
        
        return self.get_observations(), {}
    
    def render(self):
        match self.render_mode:
            case "human":
                renderer.human_renderer(self.screen, self.rows, self.cols, self.size)
    
    def step(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
    
    
if __name__ == "__main__":
    env = training_environemnt()
    while True:
        obs, info = env.reset()
