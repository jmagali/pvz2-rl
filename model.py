"""The neural network. It looks at the lawn, scores every move, and guesses how well the game will go."""
import numpy as np
import torch
from torch import nn

# An untrained network picks between up to 180 moves and only one "wait". Starting the score of "wait"
# this much higher makes it wait about 90% of the time or more, so it can save up for expensive plants.
WAIT_HEAD_START = 7.0

# Turns the observations into layers that each cover the whole lawn, with shape (layers, rows, columns)
def to_layers(obs):
    plants = obs["plant_position_grid"]
    rows, cols = plants.shape[:2]
    
    layers = [plants[:, :, i] for i in range(plants.shape[2])]
    layers += [obs["plant_health_grid"], obs["zombie_health_grid"], obs["zombie_eating_grid"]]
    # Numbers about a row are repeated along it, and numbers about the whole game in every cell
    layers.append(np.repeat(obs["zombie_front"][:, None], cols, axis=1))
    for value in (*obs["sun"], *obs["seed_recharge"], *obs["game_time"]):
        layers.append(np.full((rows, cols), value))
    # The same weights are used in every cell, so the network has to be told which column it is looking at
    layers.append(np.tile(np.linspace(0, 1, cols), (rows, 1)))
    return np.stack(layers).astype(np.float32)

class PlantModel(nn.Module):
    def __init__(self, layers, choices):
        super().__init__()
        self.settings = {"layers": layers, "choices": choices}
        
        # Scans the lawn for patterns between neighbouring cells
        self.scan = nn.Sequential(
            nn.Conv2d(layers, 32, 3, padding=1), nn.ReLU(),
            nn.Conv2d(32, 64, 3, padding=1), nn.ReLU()
        )
        # Scores the choices for one cell from: the cell (64), its row (128) and the whole lawn (128)
        self.cell_scores = nn.Sequential(nn.Conv2d(320, 64, 1), nn.ReLU(), nn.Conv2d(64, choices, 1))
        self.wait_score = nn.Sequential(nn.Linear(128, 64), nn.ReLU(), nn.Linear(64, 1))
        self.value = nn.Sequential(nn.Linear(128, 64), nn.ReLU(), nn.Linear(64, 1))
        
        # Start with almost equal scores for every move, apart from the head start for waiting
        for last in (self.cell_scores[-1], self.wait_score[-1]):
            nn.init.orthogonal_(last.weight, 0.01)
            nn.init.zeros_(last.bias)
        nn.init.constant_(self.wait_score[-1].bias, WAIT_HEAD_START)
    
    # Returns the score of every move (in the environment's order) and the value of the position.
    # Moves that aren't allowed score minus infinity, so their chance of being picked is exactly 0.
    def forward(self, layers, masks):
        cells = self.scan(layers)
        row = torch.cat((cells.mean(3, keepdim=True), cells.amax(3, keepdim=True)), 1)
        lawn = torch.cat((cells.mean((2, 3)), cells.amax((2, 3))), 1)
        
        everything = torch.cat((cells, row.expand(-1, -1, -1, cells.shape[3]), lawn[:, :, None, None].expand(-1, -1, *cells.shape[2:])), 1)
        # The environment counts through the choices of one cell before moving to the next cell
        moves = self.cell_scores(everything).permute(0, 2, 3, 1).flatten(1)
        scores = torch.cat((self.wait_score(lawn), moves), 1)
        return scores.masked_fill(~masks, -torch.inf), self.value(lawn).squeeze(1)
    
    # Picks one move for a single game, following the chances the network gives
    @torch.no_grad()
    def pick_action(self, obs, mask):
        scores, _ = self(torch.from_numpy(to_layers(obs))[None], torch.from_numpy(mask)[None])
        return int(torch.multinomial(scores.softmax(1), 1))
