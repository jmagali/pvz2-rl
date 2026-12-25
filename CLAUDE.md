# pvz2-rl

A reinforcement learning project for Plants vs. Zombies 2. The goal: the player enters a level, then the AI picks the plants and plays the level.

- **Now:** build a simulated version of the game as a Gymnasium environment to train in.
- **Later:** run the real game in BlueStacks and use computer vision so the trained model can play it. Don't build this yet.

Explain reinforcement learning terms in plain language when they come up.

## Run it

Use Python 3.10 to 3.13. The code uses `match`, and `pygame` has no ready-made Windows install for 3.14.

```
python -m pip install gymnasium numpy pygame
python train.py
```

This opens a window with an empty lawn and plays random moves. It never ends by itself, so stop it with Ctrl+C. Closing the window currently crashes with `pygame.error: video system not initialized`.

There are no tests yet. To check that the environment follows Gymnasium's rules:

```
python -c "from gymnasium.utils.env_checker import check_env; from train import training_environemnt; check_env(training_environemnt())"
```

This fails until `reset` and `step` return real observations (part 2 below).

## Files

- `train.py`: the environment class and the loop that runs it. The class name is spelled `training_environemnt`.
- `renderer.py`: draws the lawn with pygame.
- `attributes/plants.json`: stats for Peashooter, Sunflower and Wall-nut. Not loaded by the code yet.

`test.py` is in `.gitignore`, so changes to it are never committed.

## How the environment is set up

- The lawn is 5 rows by 9 columns, with 3 plants and 3 seed slots for now.
- An action is `[row, column, choice]`. Choice 0 does nothing, 1 removes a plant, and 2 or more places plant number `choice - 2`.
- Observations are scaled to between 0 and 1. The last axis of `plant_position_grid` is the plant number.
- The order of plants must match between the action and `plant_position_grid`.

## Todo order

The details are in the `TODO` comments in `train.py`. When one is finished, delete its comment and update this list.

1. **Build the game**
   - [ ] Game clock: each step moves game time by a fixed amount (suggested: 0.5 seconds). Keep it separate from the pygame clock, which only slows the window down for watching.
   - [ ] Place and remove plants: load `plants.json`, and check sun cost, recharge time and whether the cell is empty.
   - [ ] Sun and plant behaviour: sunflowers make sun, peashooters shoot. Suggested: add sun to the counter automatically instead of making the AI collect it.
   - [ ] Zombies: spawn, walk, eat plants, die. Add winning and losing.
2. **Connect the AI**
   - [ ] Return real observations that match `observation_space`, and add zombies to it. Suggested: total zombie health per cell, so no zombie limit is needed.
   - [ ] Return a reward, and `terminated` when the level is won or lost.
   - [ ] Pass the `check_env` command above.
3. **Clean up the window code**
   - [ ] Only open the window when `render_mode` is `"human"`, so training runs faster.
   - [ ] Move drawing and window events out of `reset` and `step`, redraw as the game changes, and make closing the window stop the loop cleanly.
4. **Later**
   - [ ] Get actions from a trained model instead of random moves.
   - [ ] More plants, up to 7 seed slots, plant food and lawn mowers.

**Open question:** `blocks_zombies` is `false` for Peashooter and Sunflower, but zombies stop to eat them in the real game. Confirm what it should mean before writing zombie movement.

## Training machine

A Windows laptop with an Intel Core Ultra 7 356H, 32 GB of RAM and integrated graphics only. Don't assume an NVIDIA GPU or CUDA.
