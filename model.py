"""The neural network. It looks at the lawn, scores every move, and guesses how well the game will go."""
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

# An untrained network picks between up to 180 moves and only one "wait". Starting the score of "wait"
# this much higher makes it wait about 90% of the time or more, so it can save up for expensive plants.
WAIT_HEAD_START = 7.0

# Turns the observations into layers that each cover the whole lawn, with shape (layers, rows, columns)
def to_layers(obs):
    plants = obs["plant_position_grid"]
    rows, cols, kinds = plants.shape
    numbers = (*obs["sun"], *obs["seed_recharge"], *obs["game_time"])
    
    # Filling in one array is quicker than stacking many small ones
    layers = np.empty((kinds + 5 + len(numbers), rows, cols), dtype=np.float32)
    layers[:kinds] = plants.transpose(2, 0, 1)
    layers[kinds] = obs["plant_health_grid"]
    layers[kinds + 1] = obs["zombie_health_grid"]
    layers[kinds + 2] = obs["zombie_eating_grid"]
    # Numbers about a row are repeated along it, and numbers about the whole game in every cell
    layers[kinds + 3] = obs["zombie_front"][:, None]
    for i, number in enumerate(numbers):
        layers[kinds + 4 + i] = number
    # The same weights are used in every cell, so the network has to be told which column it is looking at
    layers[-1] = np.arange(cols) / (cols - 1)
    return layers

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
        
        # The first layer adds up what it makes of the cell, its row and the lawn. Doing the three parts separately
        # gives the same result, without repeating the work for the row and the lawn in every cell.
        first, *rest = self.cell_scores
        for_cell, for_row, for_lawn = first.weight.split((cells.shape[1], row.shape[1], lawn.shape[1]), 1)
        mixed = F.conv2d(cells, for_cell, first.bias) + F.conv2d(row, for_row) + F.conv2d(lawn[:, :, None, None], for_lawn)
        for layer in rest:
            mixed = layer(mixed)
        # The environment counts through the choices of one cell before moving to the next cell
        moves = mixed.permute(0, 2, 3, 1).flatten(1)
        scores = torch.cat((self.wait_score(lawn), moves), 1)
        return scores.masked_fill(~masks, -torch.inf), self.value(lawn).squeeze(1)
    
    # Picks one move for a single game, following the chances the network gives
    @torch.no_grad()
    def pick_action(self, obs, mask):
        scores, _ = self(torch.from_numpy(to_layers(obs))[None], torch.from_numpy(mask)[None])
        return int(torch.multinomial(scores.softmax(1), 1))
