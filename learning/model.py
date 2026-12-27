"""The neural network. It looks at the lawn, scores every move, and guesses how well the game will go."""
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from simulation.environment import EXTRA_CHOICES

# An untrained network picks between up to 315 moves and only one "wait". Starting the score of "wait"
# this much higher makes it wait about 90% of the time or more, so it can save up for expensive plants.
WAIT_HEAD_START = 8.0

# Turns the observations into layers that each cover the whole lawn, with shape (layers, rows, columns)
def to_layers(obs):
    plants = obs["plant_position_grid"]
    rows, cols, kinds = plants.shape
    grids = [obs[name] for name in (
        "plant_health_grid", "plant_asleep_grid", "plant_count_grid", "plant_boost_grid", "zombie_health_grid", "zombie_eating_grid",
        "zombie_held_grid", "zombie_slowed_grid", "zombie_speed_grid", "zombie_flying_grid", "zombie_submerged_grid",
        "zombie_guard_grid", "zombie_crush_grid", "zombie_thing_grid", "zombie_food_grid", "ally_health_grid", "dinosaur_charmed_grid", "grave_health_grid", "grave_sun_grid", "grave_food_grid", "water_grid", "tide_grid",
        "plant_frost_grid", "ice_health_grid", "endangered_grid", "flower_grid"
    )]
    grids += [grid for grid in obs["ground_grid"].transpose(2, 0, 1)]
    grids += [grid for grid in obs["tile_grid"].transpose(2, 0, 1)]
    grids += [grid for grid in obs["dinosaur_grid"].transpose(2, 0, 1)]
    # Numbers about a row are repeated along it, and numbers about the whole game in every cell
    grids += [obs[name][:, None] for name in ("zombie_front", "mowers", "windy_rows")]
    grids += [number for name in (
        "sun", "plant_food", "sky_sun", "world", "jam", "night", "cold", "ambush", "choosing", "chosen", "seed_recharge", "zombies_coming",
        "challenges", "challenge_numbers", "planning",
        "level_progress", "next_wave_flag", "next_flag"
    ) for number in obs[name].ravel()]
    
    # Filling in one array is quicker than stacking many small ones
    layers = np.empty((kinds + len(grids) + 1, rows, cols), dtype=np.float32)
    layers[:kinds] = plants.transpose(2, 0, 1)
    for i, grid in enumerate(grids, kinds):
        layers[i] = grid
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
        # Scores bringing each plant, before the level starts, and sending for the zombies. A cell also has choices that aren't
        # plants.
        self.plant_scores = nn.Sequential(nn.Linear(128, 64), nn.ReLU(), nn.Linear(64, choices - EXTRA_CHOICES + 1))
        # Scores sending off the lawn mower of a row from: the row (128) and the whole lawn (128)
        self.mower_scores = nn.Sequential(nn.Linear(256, 64), nn.ReLU(), nn.Linear(64, 1))
        self.value = nn.Sequential(nn.Linear(128, 64), nn.ReLU(), nn.Linear(64, 1))
        
        # Start with almost equal scores for every move, apart from the head start for waiting
        for last in (self.cell_scores[-1], self.wait_score[-1], self.plant_scores[-1], self.mower_scores[-1]):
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
        plants = self.plant_scores(lawn)
        rows = row.squeeze(3).transpose(1, 2)
        mowers = self.mower_scores(torch.cat((rows, lawn[:, None].expand(-1, rows.shape[1], -1)), 2)).squeeze(2)
        # Sending for the zombies is the last move
        scores = torch.cat((self.wait_score(lawn), moves, plants[:, :-1], mowers, plants[:, -1:]), 1)
        return scores.masked_fill(~masks, -torch.inf), self.value(lawn).squeeze(1)
    
    # Picks one move for a single game, following the chances the network gives
    @torch.no_grad()
    def pick_action(self, obs, mask):
        scores, _ = self(torch.from_numpy(to_layers(obs))[None], torch.from_numpy(mask)[None])
        return int(torch.multinomial(scores.softmax(1), 1))
