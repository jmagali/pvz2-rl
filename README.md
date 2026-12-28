# pvz2-rl

An AI that learns to play **Plants vs. Zombies 2**. It picks its own plants, plays the level, and gets better by playing thousands of games in a simulator built for this project.

![The AI playing a Modern Day level](docs/images/playing.gif)

*A model after 1 million training steps, playing a Modern Day level.*

**Where the project is now**

- [x] A simulator of the game, with 83 plants, 11 worlds and special levels
- [x] Training, testing and comparing models
- [ ] Playing the real game in BlueStacks with computer vision ([the plan](#what-comes-next-the-real-game))

**Contents:** [Quick start](#quick-start) · [Requirements](#requirements) · [Features](#features) · [Commands](#commands) · [How it learns](#how-it-learns) · [Tech stack](#tech-stack) · [Project structure](#project-structure) · [What comes next](#what-comes-next-the-real-game)

## Quick start

You need Python 3.10 to 3.13. First get the project and make a virtual environment:

```
git clone https://github.com/jmagali/pvz2-rl.git
cd pvz2-rl
python -m venv .venv
```

Turn the environment on. It keeps these packages apart from your other projects:

| System | Command |
|---|---|
| Windows, PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows, Command Prompt | `.venv\Scripts\activate.bat` |
| Linux and macOS | `source .venv/bin/activate` |

Then install everything the project needs:

```
python -m pip install -r requirements.txt
```

Now run these files:

| Step | Command | What it does |
|---|---|---|
| 1 | `python checks/run_all.py` | Checks that everything works. Takes about a minute. |
| 2 | `python train.py` | Opens the game. There is no trained model yet, so it plays random moves. Press **P** to play yourself. |
| 3 | `python ppo.py` | Trains a model and saves it in `models/`. Press Ctrl+C once to stop and save. |
| 4 | `python charts.py` | Shows in the browser how the training went. |
| 5 | `python train.py` | Now plays with your best model. |

> **Careful with the names:** `ppo.py` does the training. `train.py` only opens the window to watch or play.

For a first try, `python ppo.py --steps 500000` is much shorter than a full run.

## Requirements

| | Minimum | Good to have |
|---|---|---|
| **Python** | 3.10 to 3.13 | 3.13 |
| **Processor** | Any recent 64-bit one | More cores, which train faster |
| **Memory** | 8 GB, for one run at a time | 16 GB or more, to train 3 runs side by side |
| **Free disk space** | About 2 GB, mostly for PyTorch | The same |
| **Graphics card** | Not needed | Training doesn't use one |
| **Screen** | About 1400 x 700 pixels for the game window | 1920 x 1080 |

- **Python 3.14 doesn't work on Windows yet**, because `pygame` has no ready-made install for it.
- **Memory:** one training run used up to 3.6 GB when we measured it.
- **Time:** a full run is 10 million steps. At 900 steps a second that takes about 3 hours. A test machine with 4 processor cores reached 600 to 950.
- **System:** it is made for a Windows laptop and also tested on Linux. macOS should work, but we have not tested it.

## Features

### All 11 worlds

Levels are made up at random, and go from world to world so that the AI learns the game and not one level. Each world has its own zombies, tiles and tricks.

![One level from each of the 11 worlds](docs/images/worlds.png)

| World | What is special there |
|---|---|
| Ancient Egypt | Graves and sandstorms |
| Pirate Seas | Planks over the water, and raiding parties |
| Wild West | Minecarts that move plants to another row |
| Far Future | Power tiles that share plant food, and bot swarms |
| Dark Ages | Night without falling sun, and graves with sun or plant food |
| Big Wave Beach | Tides that come and go |
| Frostbite Caves | Cold winds that freeze plants, slider tiles and snowstorms |
| Lost City | Gold tiles that make sun, traps and parachutes |
| Neon Mixtape Tour | Music that changes what the zombies can do |
| Jurassic Marsh | Dinosaurs that help the zombies |
| Modern Day | Portals to other worlds |

Zombies use their real abilities, such as throwing imps, surfing, stealing sun and turning plants into sheep. The numbers come from the [Plants vs. Zombies Wiki](https://plantsvszombies.wiki.gg). What the wiki doesn't say is a guess, and all guesses are listed in [`docs/`](docs) and the two `GUESSES.md` files.

### 83 plants, with plant food

![Choosing plants for a Jurassic Marsh level](docs/images/choose-plants.png)

- All plants from the worlds and the ones for gems. Plants for real money, plants from seed packets and mints are left out.
- Up to 7 plants for each level, chosen after seeing which zombies come.
- Plant food works for every plant that has an effect in the real game.
- Some plants are fired by hand, such as Coconut Cannon and Banana Launcher.

### Special levels

About 40% of the random levels have an extra rule, and the AI can see which one.

| | Level | The rule | `--level` |
|---|---|---|---|
| <img src="docs/images/conveyor-belt.png" width="300" alt="Conveyor belt"> | **Conveyor belt** | A belt brings the plants. They cost no sun, and there is nothing to choose. | `conveyor` |
| <img src="docs/images/last-stand.png" width="300" alt="Last Stand"> | **Last Stand** | Plant everything first while time stands still, and then send for the zombies. | `last_stand` |
| <img src="docs/images/locked.png" width="300" alt="Locked and Loaded"> | **Locked and Loaded** | All or most of the plants are given. | `locked` |
| <img src="docs/images/endangered.png" width="300" alt="Save Our Seeds"> | **Save Our Seeds** | The plants on striped tiles have to survive. | `endangered` |
| <img src="docs/images/flowers.png" width="300" alt="Flowers"> | **Flowers** | Zombies may not walk over the line of flowers. | `flowers` |
| <img src="docs/images/mold.png" width="300" alt="Mold"> | **Mold** | Nothing can be planted on the mold. | `mold` |
| <img src="docs/images/max-plants.png" width="300" alt="Few plants"> | **Few plants** | Only so many plants can be on the lawn at the same time. | `max_plants` |
| <img src="docs/images/lose-limit.png" width="300" alt="Keep your plants"> | **Keep your plants** | The zombies may only destroy so many plants. | `lose_limit` |
| <img src="docs/images/spend-limit.png" width="300" alt="Spend little sun"> | **Spend little sun** | Only so much sun can be spent in the whole level. | `spend_limit` |
| <img src="docs/images/produce-sun.png" width="300" alt="Collect sun"> | **Collect sun** | Collect a certain amount of sun before the level ends. | `produce_sun` |
| <img src="docs/images/quick-kills.png" width="300" alt="Quick kills"> | **Quick kills** | Defeat a number of zombies within a few seconds. | `quick_kills` |
| <img src="docs/images/no-mowers.png" width="300" alt="No lawn mowers"> | **No lawn mowers** | There are no lawn mowers to save a row. | `no_mowers` |

They work in every world, and a few levels have two of these rules at once. Use the last column to play or train on only one kind, such as `python train.py --level mold`.

### Play it yourself

Press **P** in the window of `train.py`.

| Do this | To |
|---|---|
| Click a seed packet, then a tile | Plant |
| Move the mouse over sun | Collect it |
| Click the plant food or press **F**, then click a plant | Use plant food |
| Click the shovel, then a plant | Dig it up |
| Click a lawn mower | Send it off |
| Click a loaded Coconut Cannon or Magnifying Grass | Fire it |
| Click a Banana Launcher, then a tile | Fire at that tile |
| Click a minecart, then a tile of its rail | Move it |
| Right-click or **Esc** | Put down what you picked up |
| **1** to **8** | Change the speed, from 1x to 100x |
| **R** | Start a new level |
| **P** | Go back to watching the AI |

### Watch it train

`python ppo.py --watch` shows all 48 practice games at once. Click a lawn to see it big.

![48 training games in one window](docs/images/training-window.png)

### Compare the results

`python charts.py` makes one page with the wins of every run, the plants the AI likes, and its results in each world and kind of special level. Click a game in the list to see its lawn at the end.

![The page with the results of 6 runs](docs/images/charts.png)

*Six short runs of 1 million steps. They won 27% of the 300 leaderboard levels on average, from 15% to 42%.*

## Commands

### `ppo.py`: train

| Command | What it does |
|---|---|
| `python ppo.py` | Trains a new model for 10 million steps |
| `python ppo.py --steps 2000000` | Trains for another number of steps |
| `python ppo.py --runs 3` | Trains 3 models side by side, and shows their average and worst |
| `python ppo.py --watch` | Shows the practice games while it trains, which is slower |
| `python ppo.py --resume` | Continues the run that was trained last |
| `python ppo.py --resume run_001` | Continues that run |
| `python ppo.py --level dark_ages` | Only trains in one world, or on one kind of special level, such as `conveyor` |
| `python ppo.py --rank` | Tests all saved models again and updates the leaderboard |
| `python ppo.py --seed 1` | Repeats a run, with the same `--threads` and `--envs` |

Runs differ a lot by luck. To find out whether a change helps, use `--runs 3` and compare the average, not the best run.

### `train.py`: watch or play

| Command | What it does |
|---|---|
| `python train.py` | Plays with the best model on the leaderboard |
| `python train.py --model run_001` | Plays with that model |
| `python train.py --level lost_city` | Stays in one world, or on one kind of special level, such as `last_stand` |
| `python train.py --random` | Plays random moves |

### `charts.py`: see the results

| Command | What it does |
|---|---|
| `python charts.py` | Opens the page with all runs |
| `python charts.py run_002 run_003` | Starts with only these runs |
| `python charts.py --watch` | Keeps the page up to date during training |
| `python charts.py --no-open` | Only writes the page, to `models/charts.html` |

Add `--help` to any of the three to see all options.

### What a run saves

Everything goes into `models/`, which is not committed.

| File | What is in it |
|---|---|
| `run_001.pt` | The model, and where training stopped |
| `run_001.csv` | The results of every round |
| `run_001_games.jsonl` | What happened in each training game |
| `leaderboard.txt` | All models, ranked by their wins on 300 levels that training never uses |

New plants, zombies or observations change the shape of the network. Older models then no longer fit and have to be trained again.

## How it learns

This is **reinforcement learning**: nobody tells the AI which move is right. It tries things, gets points, and slowly does more of what worked.

```mermaid
flowchart LR
    G["Simulated game"] -- "what it sees" --> M["Neural network"]
    M -- "a move" --> G
    G -- "points" --> P["PPO"]
    P -- "small improvements" --> M
```

- **What it sees:** the plants, roughly how healthy everything is, where zombies are and what they can do there, sun, recharging seeds, the waves and the rules of the level. It only gets what can later be read from the screen of the real game.
- **What it can do:** wait, plant, use plant food, dig, fire a plant, move a minecart, send off a lawn mower, and choose its plants before the level. It makes one move every half second of game time. Moves that aren't possible are ruled out.
- **Points:** for hurting zombies, plus 1 for winning and minus 1 for losing. It loses points when zombies come closer, and gets them back for removing those zombies.
- **PPO** (Proximal Policy Optimization) is the method that improves the network. It takes small steps, so that one lucky game can't ruin what it already learned.

## Tech stack

| Package | Used for |
|---|---|
| [PyTorch](https://pytorch.org) | The neural network, on the processor |
| [Gymnasium](https://gymnasium.farama.org) | The standard way to connect a game to a learning program |
| [NumPy](https://numpy.org) | Fast tables of numbers for what the AI sees |
| [pygame](https://www.pygame.org) | The window. All plants and zombies are drawn in code, without image files. |

These four are the only packages you have to install, and [`requirements.txt`](requirements.txt) lists the versions that work. PPO is written in this project, without a training library. The charts page is plain HTML and JavaScript, and needs no internet.

## Project structure

```
pvz2-rl/
├── ppo.py                  Trains the model
├── train.py                Opens the window to watch the AI or play
├── charts.py               Makes the page with the results
├── requirements.txt        The packages to install
├── LICENSE                 The MIT license
├── CLAUDE.md               Detailed notes on how everything works
│
├── simulation/             The game itself, without any drawing
│   ├── game.py             The rules: planting, shooting, walking, winning
│   ├── environment.py      What the AI sees, its moves and its points
│   ├── levels.py           Makes up random levels
│   ├── pieces.py           Plants, zombies, shots and units
│   ├── attributes.py       Reads the stats
│   ├── plant_rules/        Special plants, one file per world
│   ├── plant_food/         What plant food does, one file per world
│   ├── zombie_rules/       Special zombies, one file per zombie
│   ├── elements/           Tiles, ambushes, dinosaurs, portals and so on
│   └── challenges/         Special levels, one file per kind
│
├── learning/               The network and the saved runs
│   ├── model.py            The neural network
│   ├── runs.py             Saves, loads and ranks runs
│   ├── games.py            Remembers what happened in each game
│   └── progress.py         The table for several runs at once
│
├── display/                Everything you see
│   ├── window.py           The game window
│   ├── renderer.py         Draws the game
│   ├── controls.py         Clicks and keys
│   ├── watch.py            The window that shows the training
│   ├── charts_template.html
│   ├── plant_models/       How the plants look
│   ├── zombie_models/      How the zombies look
│   ├── element_models/     How special tiles and levels look
│   └── world_themes/       How each world looks
│
├── attributes/             The numbers, as JSON files
│   ├── plants/             One file per world
│   ├── zombies/            One file per zombie, in the folder of its world
│   ├── challenges/         Plants and sun of real special levels
│   ├── worlds.json         What each world has
│   └── levels.json         A fixed, easy level
│
├── checks/                 Tests. run_all.py runs them.
├── docs/                   Notes from the wiki, our guesses, and images
└── models/                 Made by training, and not committed
```

Most plants, zombies and level types have their own files. Deleting the files of a zombie takes it out of the game again. [`CLAUDE.md`](CLAUDE.md) explains how to add new ones.

## What comes next: the real game

> **None of this is built yet.** It is the current idea, and details can still change.

The goal is that you start a level in the real game, and the AI picks the plants and plays it. The game runs in **BlueStacks**, a program that runs Android apps on a PC. The model never touches the game's code: it looks at the screen and taps, like a person.

```mermaid
flowchart LR
    B["Real game in BlueStacks"] -- "screenshot" --> V["Computer vision"]
    V -- "same observations as in the simulator" --> M["Trained model"]
    M -- "move" --> T["Taps on the screen"]
    T --> B
```

1. **Capture the screen**, and find where the lawn, the seed packets and the sun counter are.
2. **Read the screen with computer vision:** which plant is on which tile, where zombies are and what kind they are, the sun, the recharging seeds and the progress bar.
3. **Fill in the same observations** that the simulator gives. The trained model then doesn't notice the difference, and `environment.py` is the list of what has to be read.
4. **Turn moves into taps**, such as a tap on a seed packet and then on a tile. The program also has to collect the sun, which the simulator does by itself for the AI.
5. **Test step by step:** first only read the screen and compare it with what a person sees, then let the AI suggest moves, and only then let it play.

**What was already done for this**

- The AI doesn't get exact health, exact times or the number of zombies that will come, because the screen doesn't show them.
- It makes at most two moves per second of game time.

**What will be hard**

- **Differences from the simulator.** Our guesses may be wrong, and plants in the real game may have higher levels. The simulator can be corrected and the model trained again.
- **Speed.** Reading the screen, choosing and tapping has to fit into half a second.
- **Mistakes in reading.** Plants and zombies overlap, and explosions hide things. It may help to train with small mistakes added to what the AI sees.
- **Allowed moves.** The simulator knows which moves are possible. For the real game, this has to be worked out from what is on the screen.

## Good to know

- Left out on purpose: Zombosses, and levels that are games of their own, such as Vasebreaker and Beghouled.
- This is a fan project for learning. It is not connected to PopCap or Electronic Arts, who own Plants vs. Zombies. Check the game's terms of service before you let a program play it.

## License

The code is under the [MIT license](LICENSE): you may use, change and share it, as long as you keep the license text with it. This doesn't cover Plants vs. Zombies itself, such as its name and characters, or texts quoted from the wikis in `docs/`.
