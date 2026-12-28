# pvz2-rl

A reinforcement learning project for Plants vs. Zombies 2. The goal: the player enters a level, then the AI picks the plants and plays the level.

- **Now:** build a simulated version of the game as a Gymnasium environment to train in.
- **Later:** run the real game in BlueStacks and use computer vision so the trained model can play it. Don't build this yet.

Explain reinforcement learning terms in plain language when they come up.

## Workflow

When the user suggests a change to how we work, add it to this list.

- Make a separate commit for each feature, even when several are asked for together. Commit each one when it is finished, because features that change the same files are hard to separate afterwards.

## Run it

Use Python 3.10 to 3.13. The code uses `match`, and `pygame` has no ready-made Windows install for 3.14.

```
python -m pip install -r requirements.txt
python ppo.py
python train.py
```

`requirements.txt` has ranges and not exact versions, because the newest `numpy` and `torch` don't support Python 3.10. Add new packages there.

`ppo.py` trains the model without a window, as fast as the processor allows. Each new run gets its own file in `models/`, such as `run_001.pt`, and a `run_001.csv` with the results of every round, to see whether it got better or worse. That folder is not committed. See `python ppo.py --help` for its options.

A new run is 10 million steps, or as many as you give with `--steps`. That number is an estimate, not the result of comparing full runs: 6 runs of 1 million steps won 27% of the test levels on average, and most were still getting better. At 900 steps a second it takes about 3 hours. By default every training game is a new random level, and the levels go from world to world: Ancient Egypt, Pirate Seas, Wild West, Far Future, Dark Ages, Big Wave Beach, Frostbite Caves, Lost City, Neon Mixtape Tour, Jurassic Marsh and Modern Day, and then from the start. About 40% of these levels are special ones, such as with a conveyor belt or a limit. `python ppo.py --level dark_ages` stays in one world, `--level conveyor` only makes that kind of special level, and `--level level_1` repeats one level. Each run uses its own number as its seed, so new runs differ from each other. `--seed 1` repeats the training of run 1, but only with the same `--threads` and `--envs`. Results differ a lot from run to run, so judge a change by the average and the worst of at least 3 runs, never by the best one.

- **Stop:** press Ctrl+C once. It finishes the round, tests the model, saves and exits. Pressing it twice quits without saving.
- **Resume:** `python ppo.py --resume` continues the run that was trained last, and `--resume run_001` a specific one. It keeps using the same file. Without `--steps`, a run that was stopped finishes its planned steps.
- **Several at once:** `python ppo.py --runs 3` trains 3 new runs side by side and ends with their average and worst. Use this to judge a change. A table shows how each run is doing and is updated in place. When the output goes to a file, every run prints its own lines instead, starting with its name. Ctrl+C stops and saves all of them.
- **Watch the training:** `python ppo.py --watch` trains as usual, and also shows all the practice games in one window. It is slower, but gives exactly the same model. Click a lawn to show it big, and click again or press Esc to go back. Space stops the drawing, which trains at nearly full speed. Up and Down draw more or less often. Closing the window only ends the watching: the training goes on in the terminal. With `--runs 3` every run opens a window of its own.
- **Older models:** adding plants or zombies or changing the observations changes the shape of the network, so older models can't play or be resumed. The leaderboard lists them last.
- **Compare:** `models/leaderboard.txt` ranks all runs by their wins on 300 random test levels, tested when training ends or is stopped. Until then a run says `untested`, and `test_wins` in its `.csv` shows how it is doing. The best model within a run is picked on 200 other levels, so a lucky pick doesn't raise its rank. Differences of a few points between runs are still luck. After changing the game, the zombies or `levels.py`, run `python ppo.py --rank` to test every model again, because old scores no longer compare.
- **Graphs:** `python charts.py` opens a page in the browser that graphs the `.csv` of every run, to see how each one developed and to compare them. `python charts.py run_002 run_003` starts with only those, and the others can be switched on in the page. `--watch` keeps the page up to date while training is going on, `--folder` reads another folder, and `--no-open` only writes the page. Its main number is `test_wins`. Two tests a few points apart are the same as far as we can tell.
- **Plants and games:** the bottom of that page shows which plants the AI selected, how often it planted them, and its wins and losses for each world and each kind of special level. Click a game to see its lawn at the end. It shows the 300 games of the leaderboard test or the latest 2,000 training games of each run (`TRAINING_GAMES` in `charts.py`). Runs from before this was added have no training games, and `python ppo.py --rank` gives them the test games. Look here first when a run stops getting better, because the average hides a world that it always loses.

`train.py` opens a window and plays the level with the best model on the leaderboard, or the one given with `--model run_001`. Without a model, or with `--random`, it plays random moves. It plays a new random level every game, going from world to world, unless you add `--level level_1`, a world such as `--level lost_city` or a kind of special level such as `--level last_stand`. When the level is won or lost, the result stays on screen until you start again. Close the window to stop. The bar on the left and the title of the window say who is playing, such as `run_003 (79% wins)` with the score from the leaderboard.

- **Play yourself:** press P or click "Play yourself". This starts a new level. Choose up to 7 plants and click "Start the level". Then click a seed packet, then a cell. Move the mouse over sun to pick it up. The shovel removes a plant, clicking a lawn mower sends it off, and clicking a Coconut Cannon fires it. Magnifying Grass is the same but takes 50 sun for each shot, and for Banana Launcher you click a target after it. Zombies that glow green leave plant food, which is counted next to the progress bar. Click it or press F, and then click a plant. Right-click or Esc puts down what you picked up. Press P again to go back to the AI.
- **Last Stand:** plant first, while time stands still, and then click "Send for the zombies" below the lawn.
- **Start again:** press R, or click the lawn when the level is over.
- **Speed:** press 1 to 8, or click the buttons in the bottom left, for 1x, 2x, 3x, 4x, 10x, 25x, 50x or 100x speed.

To check that everything still works, run this. It tests the rules of the plants, the clicks and keys, and whether the environment follows Gymnasium's rules. It takes about a minute.

```
python checks/run_all.py
```

## Files

Commands are in the main folder. The rest is grouped into `simulation/` (the game and the environment), `display/` (the window), `learning/` (the network and saved runs), `attributes/` (stats) and `checks/` (tests).

- `train.py`: the command that opens the window to watch the AI play. Training itself is in `ppo.py`.
- `learning/model.py`: the neural network (`PlantModel`). It scores each move from the cell, its row and the whole lawn, using the same weights in every cell.
- `ppo.py`: trains the model with our own PPO, a method that improves the model in small steps. No training library, on purpose.
- `learning/games.py`: remembers what happened in each finished game (`record_of`). Training games go into `models/run_001_games.jsonl`, about 0.4 KB each, and the games of the leaderboard test into the `.pt` file. Recording them takes no noticeable time.
- `learning/runs.py`: saves and loads runs, and writes the leaderboard. Each file holds the best model and also where training stopped, to resume from.
- `simulation/environment.py`: the environment class: what the AI sees, its moves and its reward. The class name is spelled `training_environemnt`.
- `simulation/game.py`: the simulated game (`Game`). It does not use pygame or Gymnasium.
- `simulation/attributes.py`: reads the files in `attributes/`, and has the default stats and what each of them means for zombies (`ZOMBIE_DEFAULTS`).
- `simulation/pieces.py`: the small classes on the lawn (`Plant`, `Zombie`, `Projectile` and so on) and the units, such as `to_ticks`.
- `simulation/plant_rules/`: what plants do that their stats can't describe, in one file per world. Its `__init__.py` explains the moments at which `game.py` calls these rules, such as `act`, `hit` and `eaten`. A plant that only shoots or explodes needs no rules.
- `simulation/plant_food/`: what plant food does to each plant, in one file per world. Its `__init__.py` explains how. The numbers are in `plant_food` in the stats of the plant. What several plants do is in `shared.py`.
- `simulation/zombie_rules/`: the same for zombies, in one file per zombie, found by its name. Its `__init__.py` explains the moments, such as `act`, `meets`, `struck` and `died`. What several zombies do is in `shared.py`, such as pushing barrels and throwing imps. A zombie that only walks and eats needs no rules.
- `simulation/elements/`: the special things of the worlds, such as tiles, ambushes, dinosaurs and portals, in one file per thing. Its `__init__.py` explains the moments, such as `make`, `start` and `tick`. What several do is in `shared.py`, such as ambushes and free tiles.
- `simulation/challenges/`: what makes a level special, such as a conveyor belt, a limit or an extra goal, in one file per kind. Its `__init__.py` explains the moments and sets how many levels are special (`SPECIAL_LEVELS`).
- `simulation/levels.py`: makes up random levels (`random_level`) out of waves of the zombies of one world. The numbers at the top set how hard they are, and follow the wave tables of hard levels on plantsvszombies.wiki.gg. Every level starts with the same sun. Guesses: the time before the first wave, between waves and within one wave.
- `display/renderer.py`: draws the game with pygame: the lawn, the zombies, the bar on the left, the level progress below the lawn and the plant chooser. It also decides where everything is in the window. The cards in the plant chooser (`choice_cards`) get smaller when there are more plants, so that all of them fit.
- `display/plant_models/`: how the plants look, in one file per world, like `attributes/plants/`. A new plant needs a function in the file of its world and a line in `MODELS` there, and in `SHOTS` if it shoots something else than peas. Without those it gets a purple placeholder. Colours and shapes that several worlds use are in `shared.py`, such as pea heads, mushrooms and the arm of a -pult. Keep the models simple flat shapes. Plants and zombies have cute eyes (`draw_eyes`) with large pupils and a glint, but no mouths.
- `display/zombie_models/`: how the zombies look, in one file per zombie, found by its name. Its `__init__.py` explains what can be in such a file, such as `SIZE` and `EFFECTS`. `clothes/` has the clothes of the ordinary zombies of each world, and `shared.py` the shapes that many use, such as `dressed`, `imp` and `gargantuar`.
- `display/world_themes/`: how the tiles and the left edge of each world look, in one file per world.
- `display/element_models/`: how the special things of each world and the special levels look, in one file per thing, with the same name as in `simulation/elements/` or `simulation/challenges/`. Its `__init__.py` explains what can be in such a file.
- `display/window.py`: the window (`Window`). It draws, handles clicks and keys, sets the speed, and announces big waves. `train.py` tells it the name of the model to show. The environment knows nothing about it.
- `display/controls.py`: what the person at the window clicks and presses (`Controls`): speed, playing yourself, and the picked-up plant or shovel. Only used by the window.
- `attributes/plants/`: stats for the plants, in one file per world. `WORLDS` in `game.py` lists the worlds in order. A plant only lists what differs from `PLANT_DEFAULTS` in `game.py`, which also explains each value. New plants go at the end of their world's file. That changes the numbers of the plants in later worlds, so older models stop fitting. The stats come from plantsvszombies.wiki.gg (level 1). Everything that is a guess is listed in `GUESSES.md` in that folder: keep it up to date.
- `attributes/zombies/`: stats for the zombies, in one file per zombie in the folder of its world. `shared` has the ones that every world has. A zombie only lists what differs from `ZOMBIE_DEFAULTS`. They come from plantsvszombies.wiki.gg and plantsvszombies.fandom.com. Everything that is a guess is listed in `GUESSES.md` in that folder: keep it up to date.
- `attributes/worlds.json`: for each world its name, how common plain, Conehead and Buckethead Zombies are (`mix`), how often a wave brings plant food (`food`), what is special about its levels, which special things its levels can have and how likely each is (`elements`), and how its ordinary zombies differ (`zombies`).
- `attributes/challenges/`: the plants and sun of real special levels, by world.
- `attributes/levels.json`: starting sun, falling sun and when each zombie spawns. The level is made up, easy, and has no `waves`. Random levels are not in here.
- `checks/plant_food_effects/`: what plant food has to do for each plant, in one file per world. `checks/plant_food.py` runs them.
- `checks/zombie_abilities/`: what each special zombie has to do, in one file per zombie. `checks/zombies.py` runs them.
- `checks/`: small test scripts. `run_all.py` runs them all, apart from these: `each.py` also does a tiny training run (use a copy of the code, because it writes `models/`), `same_env.py` makes a fingerprint of 30 games to prove that a change has no effect, `simple_player.py` measures how hard the levels are, and `speed.py` measures training speed.
- `checks/world_elements/`: the same for the special things of the worlds. `checks/elements.py` runs them, and `checks/element_games.py` plays random games with them.
- `checks/level_types/`: the same for special levels. `checks/level_types.py` runs them.
- `docs/`: what the wiki says about the plants (`plants.md`), plant food (`plant_food.md`), the zombies (`zombies.md`), the special things of the worlds and what we guessed there (`elements.md`), special levels and our guesses there (`special_levels.md`), and about hard levels, graves, water and cold winds (`levels.md`), so that it doesn't have to be looked up again.
- `README.md`: the introduction for people who are new here, with its pictures in `docs/images/`. Update it when the commands, the requirements or the features change. In tables, put a picture in the same cell as its text: GitHub shrinks a column with only pictures to nothing on narrow screens.
- `charts.py`: the command that draws the training runs. It reads the `.csv`, `.pt` and `_games.jsonl` files and writes `models/charts.html`, one page that needs no internet. How the page looks and what it calculates is in `display/charts_template.html`, in plain JavaScript without libraries. A run's colour and dashes come from the number in its name, so they stay the same when other runs are added or hidden.
- `learning/progress.py`: the table with the progress of several runs (`RunsProgress`). `ppo.py` gives each of those runs the hidden option `--report`, so that it prints its news in a form this file can read. New numbers for the table go through `say` in `train`.
- `display/watch.py`: the window of `ppo.py --watch` (`TrainingWindow`). It only looks at the games, and `ppo.py` calls it after every tick and between parts of the learning and testing. It draws the lawns with `draw_pieces` in `renderer.py`, like the normal window.

`test.py` is in `.gitignore`, so changes to it are never committed.

## How the environment is set up

- The lawn is 5 rows by 9 columns. There are 83 plants and 7 seed slots (`SEED_SLOTS` in `game.py`).
- A level starts with choosing plants (`CHOOSING` in `Game.status`). No game time passes until then. The AI picks one plant per step and always fills every slot. It can see which zombies are coming. Perfume-shroom can only be brought to levels with dinosaurs, and only be planted in the row of one. Plants with `manual`, which are Coconut Cannon, Magnifying Grass and Banana Launcher, only shoot when a person clicks them or the AI makes that move (`Game.fire`). The AI can only do it when there is something to hit.
- Random levels go through the 11 worlds in order (`LEVEL_WORLDS`), so each one comes equally often in training, in the tests and in the window. `reset(seed=5)` starts with world number `5 % 11`. A level has only the zombies and the special features of its world. `world` in a level says which one it is.
- Adding a zombie means adding its file in `attributes/zombies/<world>/`, and if needed one with the same name in `simulation/zombie_rules/`, `display/zombie_models/` and `checks/zombie_abilities/`. Nothing else has to change. Deleting those files takes it out again, which `git revert` of its commit does. The files of others must keep working then: `add_zombie` returns None for a zombie that doesn't exist.
- `share` in the stats of a zombie says how common it is in its world, `from` how far a level has to be before it can come, `most` how many one wave can have and `group` how many come together in one row. A zombie with a share of 0 only comes out of something else, such as an imp or a barrel. Each level has 2 to 7 kinds of special zombies. Their total number of zombies is the same as before there were special ones.
- Plant food comes from zombies that glow (`food` in `spawns`), about one in every four waves, and at most 3 can be kept (`Game.plant_food`). `Game.feed` uses one. An effect that takes a while is a Python generator in `Game.meals`, which runs until its next `yield` in every tick. Nothing can hurt the plant until then (`fed`). `armor` takes damage before the plant does, and holds off one blow of a Gargantuar. `boosted` plants stay stronger. The AI sees how much plant food there is, who carries it, and which plants have armor or are boosted.
- Barrels and other things are zombies too (`thing` in their stats). Nothing but damage affects them. The level is won without destroying the ones with `counts` false.
- Zombies that come out of others are `summoned`: they are not part of the health that the reward is measured with, because nobody knows how many there will be.
- Flying zombies: `"low"` is over plants that zombies walk over, and `"high"` over all plants except tall ones (`tall` in the stats of a plant). `Game.throw` sends a zombie through the air, where nothing can hit it.
- `Game.smash` is for Gargantuars: one blow destroys any plant, apart from `sturdy` ones (Primal Wall-nut) and `spiky` ones (Spikerock).
- Neon Mixtape Tour has music (`jams` in a level, `Game.jam`). It makes zombies faster or slower, and Punk, Glitter, MC Zom-B, Breakdancer, Arcade and Hair Metal Gargantuar only use their talent during their own. It is in the game because those zombies don't work without it.
- Zombies put octopuses on plants (`Game.ice` with another `kind`), turn them into sheep (`Game.enchant`) or make them stop (`Game.lull`). `Game.is_frozen` is true for all of those.
- Special levels (`CHALLENGES`): conveyor belts, given plants, Last Stand, endangered plants, flowers that zombies must not touch, mold that nothing can be planted on, limits for plants, lost plants and spent sun, goals for collected sun and quick kills, and no lawn mowers. A level has them under their name, such as `flowers`, and they work in every world. Adding one means adding its files, and deleting those takes it out again. That changes the shape of the network.
- The AI sees which rules a level has (`challenges`) and the numbers the screen shows for them, such as how many plants can still be lost (`challenge_numbers`). It also sees where the flowers and the endangered plants are. With a conveyor belt, `chosen` is what lies on the belt now (`Game.belt`).
- In a Last Stand, the status is `PLANNING` between choosing and playing. Time stands still, and the AI can only plant or send for the zombies.
- Left out on purpose: Zombosses, and levels that are games of their own, such as Sun Bombs, Vasebreaker and Beghouled.
- All levels in Dark Ages are at night (`"night"` in the level). No sun falls from the sky then, and plants that make sun can only come if they belong to the night (`"night": true` in their stats, such as Sun-shroom). The AI sees whether it is night.
- Each row has a lawn mower. It starts when a zombie passes the left edge, and clears the row once. The next zombie to get through there loses the level. People can send one off at any time, and the AI when there is a zombie in that row.
- An action is one number from 0 to 4049. 0 waits. 1 to 3960 go through every cell, with 88 choices each: remove the plant, place plant number `choice - 1`, and as the last four, fire the plant there, aim a Banana Launcher at the cell, give plant food or move the minecart of its rail there. The next 83 choose a plant to bring, and only work before the level starts. The next 5 send off the lawn mower of a row. The last one sends for the zombies in a Last Stand. `decode_action` turns a number into `(row, column, choice)`.
- `action_masks()` says which actions are allowed. The model never picks the others. The AI may only dig up a plant when it can put another kind of plant there right away, and then has to plant something before it can dig again (`diggable` in `environment.py`), because some runs learned to dig up everything. Set `AI_CAN_DIG` to `False` there to compare runs without digging. With 1 million steps it made no difference: 3 runs with it and 3 without both won 27% on average.
- A training round is 256 steps in each of 48 games (`GAMES` in `ppo.py`).
- The reward is the share of the level's total zombie health removed, plus 1 for winning or minus 1 for losing. Zombies getting closer to the house also cost reward, which killing them gives back (`threat` in `environment.py`). This only gives earlier feedback and doesn't change which strategy is best, as long as `DISCOUNT` is the same there and in `ppo.py`. A level is cut off (`truncated`) after 1,200 steps.
- Observations are scaled to between 0 and 1. The last axis of `plant_position_grid` is the plant number.
- The order of plants must match between the action and `plant_position_grid`. A plant's number is its position in all files of `attributes/plants/` together, in the order of `WORLDS`.
- Times in the JSON files are in seconds, distances are in cells, and speeds are in cells per second. The files are only read once, so restart the program after changing them.
- `Game.tick()` moves the game by 0.1 seconds, and each step runs 5 ticks. `step` is split into `start_step`, the ticks and `finish_step`, so that `window.py` can draw between ticks.
- The window draws up to 60 frames per second. `animate_tick` in `window.py` draws the in-between frames, which show positions between the last two ticks.
- The AI sees which world it is in, which music plays, and in which cells zombies fly, dive, stop shots, are things, or destroy plants without eating them (`zombie_crush_grid`). It doesn't see which kind of zombie is where, because that would be 113 more layers.
- For the AI, the game adds sun by itself (`auto_collect` in `Game`). Its suns are only drawn: falling ones are timed to reach the counter when the sun is added, and the ones plants make pop out in real time, so that they can be seen at high speeds too. A person picks up each sun (`Sun` in `game.py`) by moving the mouse over it, which works as soon as it appears. It stays until it is picked up.
- A random level has 10 to 20 waves with about 30 to 95 zombies in total, and 1 to 4 of the waves have a flag. Those are 2 to 3 times as big as the waves around them. The last wave always has a flag and is the largest. The first has only plain zombies.
- A Flag Zombie leads each wave with a flag. It arrives at the time of the wave, before the others, and is one of the zombies of that wave. It is as strong as a plain zombie.
- `waves` in a level lists when each wave comes and whether it has a flag, such as `{"time": 25.3, "flag": false}`. It is optional: `level_1` has none, so use `level.get("waves", [])`. The zombies themselves are only in `spawns`, up to 5 seconds after the time of their wave.
- All levels in Big Wave Beach have water on the right. `water` in a level says how many columns it can reach (`tide_line`) and how many are under water from each wave on (`tides`). When the water comes in, it takes the plants that can't swim and don't stand on a Lily Pad. Those pads are in `Game.pads`, below the plants in `Game.grid`, so a tile can have both. Other levels don't have this key. In water, only plants with `swims` can be planted without a pad. The AI sees which tiles are under water now, and which the water can reach. Rules can ask `game.is_wet(col)`.
- `Game.progress` says how far a level is, from 0 to 1. Every wave is an equal part of it, and it is 1 once the last wave comes. The bar below the lawn shows it, with a notch for each wave and a flag that goes up when its wave comes. `Game.waves` lists the waves, also for a level without them: then every time at which zombies come counts as one.
- The window warns for a wave with a flag 4 seconds of game time before it comes, and says when the last wave comes (`note_waves` in `window.py`). These messages stay for 2.5 seconds of real time. From 25x speed on there are none. The AI doesn't see them.
- The AI sees the waves too, but only what the bar shows a person (`level_progress`, `next_wave_flag` and `next_flag` in `environment.py`), and nothing while it is still choosing plants.
- The AI only gets what computer vision can later read from the screen of the real game. So it knows which kinds of zombies come, but not how many (`zombies_coming`). It gets no exact times, and health only in rough steps (`HEALTH_STAGES`). The window still shows everything to the person who watches, and the reward uses the exact health. Keep this in mind when you add something to the observations.
- The special things of the worlds (`simulation/elements/`): sandstorms in Ancient Egypt, planks and raiding parties in Pirate Seas, minecarts in Wild West, power tiles and bot swarms in Far Future, graves with sun or plant food in Dark Ages, low tides in Big Wave Beach, snowstorms, slider tiles and frozen plants and zombies in Frostbite Caves, gold tiles, traps and the parachute rain in Lost City, dinosaurs in Jurassic Marsh, and portals in Modern Day, which now and then also has tiles of other worlds. A level has them under their name, such as `sliders`. Adding one means adding its files and a line in `worlds.json`, and deleting those takes it out again.
- Tile Turnip gets more expensive each time, so ask `Game.cost` for the price of a plant and not its `sun_cost`. Its power tiles (`circle`) work in every world. E.M.Peach only affects zombies with `machine` in their stats.
- Special tiles are in `Game.tiles`, by tile. Nothing can be planted on `CLOSED_TILES`. The AI sees them in `tile_grid`, and the dinosaurs in `dinosaur_grid`.
- Ambushes, such as a sandstorm, replace some of the zombies of their wave, so that levels don't get larger. The window announces them, and the AI sees the warning too (`ambush`), but not which one it is. It gets no warning of portals, because the real game gives none.
- The minecart of a rail moves at once, with its plant. A person clicks the cart and then a tile of its rail.
- All levels in Ancient Egypt and 60% of those in Dark Ages have graves (`graves` in `worlds.json`). Only those have `graves` in the level: `start` is how many there are at the start, and `rising` lists when more come up, which happens at two of the waves in half of these levels. They pick random free tiles, never one with a plant. Zombies in `spawns` with `"grave": true` come out of a random grave, or from the right if there is none left. In half of these levels that happens at two waves, with 4 or 5 of the zombies of the wave. `Game.graves` holds them by tile. A grave has 700 health, and only Grave Buster can be planted on it, which can only be brought to these levels (`needs` in its stats). It stops straight shots, and lobbed shots fly over it. Plants without a zombie in front of them attack the graves in their reach, and explosions and splash hurt graves too. Zombies walk past them. The AI sees roughly how much health they have in `grave_health_grid`, and gets no reward for destroying them. Guesses: how many levels have them, that graves are only in the last 6 columns, that they count as one target for piercing shots such as boomerangs, that every kind of plant attacks them, and that a zombie needs a second to climb out, in which it can be hurt.
- All levels in Frostbite Caves have cold winds. `wind` in a level lists when each wind blows and over which `rows`, and other levels don't have this key. The winds come with some of the waves, from about the third one on. Each wind puts one more stage of frost on every plant on the lawn (`Plant.frost`). A plant with frost works as usual. With the third stage (`FROST_STAGES` in `pieces.py`) it is stuck in a block of ice (`Game.ice`) and does nothing at all, and its time stands still. The block has 600 health and works like a grave: it stops straight shots, our plants shoot at it when there is no zombie, and explosions hurt it. Graves and ice are both an `Obstacle` in the code. When the ice breaks, the plant has no frost left, and one that makes sun gives it right away. A wind is seen coming for 2 seconds, by people and by the AI (`windy_rows`). The AI also sees that a level is cold, the stage of frost of each plant and the health of the ice.
- Fire plants (`fire` in their stats) never get frost: Pepper-pult, Fire Peashooter, Snapdragon, Cherry Bomb, Jalapeno, Lava Guava and Hot Potato. The first three also warm the 3 x 3 tiles around them every 6 seconds (`warm_interval`): one stage of frost goes away, or a third of the health of the ice. The next three end all frost and ice in the area of their explosion.
- Hot Potato can only be brought to cold levels and only goes on a plant in ice. It lies in `Game.tops`, above that plant in `Game.grid`, and melts the ice in 2.5 seconds. Zombies bite the potato first, then the ice and then the plant. The shovel also takes the potato first.
- That a wind hits the whole lawn and doesn't slow plants down is how the user remembers the real game. The tables on the wiki list rows for each wind: set `WIND_ROWS` in `levels.py` to get that. Guesses: that it takes 3 winds, that frost never goes away by itself, the warning, that winds do no damage and zombies don't feel them, and that zombies have to bite through the ice first, also around plants they normally walk over.
- A zombie picks a random row when it spawns, using the environment's seed. The level is lost when one walks past the left edge in a row without a lawn mower, and won when all have spawned and died.
- Zombies can be frozen (ice, which fire melts), stunned (butter, gas or a blow), chilled or slowed (half speed, and fire only ends the chill), poisoned, or charmed (they move to `Game.allies` and fight on our side). Use the methods of `Game` for this, such as `chill` and `damage`, and never change `health` directly.
- `Game.show` shows effects such as explosions and lightning. They are drawn by `EFFECTS` in `renderer.py` and do nothing in the game.
- `blocks_zombies` means a zombie stops to eat the plant. `false` is for plants that zombies walk over, such as Spikeweed.

## Todo order

The details are in the `TODO` comments in `simulation/environment.py`. When one is finished, delete its comment and update this list.

1. **Build the game**
   - [x] Game clock: each step moves game time by 0.5 seconds. It is separate from the pygame clock, which only slows the window down for watching.
   - [x] Place and remove plants, checking sun cost, recharge time and whether the cell is empty.
   - [x] Sun and plant behaviour: sun is added to the counter automatically for the AI and picked up by a person, and peashooters shoot.
   - [x] Zombies: spawn, walk, eat plants, die. Winning and losing are tracked in `Game.status`.
2. **Connect the AI**
   - [x] Return real observations that match `observation_space`, including zombies.
   - [x] Return a reward, and `terminated` when the level is won or lost.
   - [x] Pass the `check_env` command above.
3. **Clean up the window code**
   - [x] Only open the window for watching, so training runs faster.
   - [x] Move drawing and window events out of `reset` and `step`, and redraw as the game changes.
4. **Later**
   - [x] Get actions from a trained model instead of random moves.
   - [x] Random levels, so the model learns the game in general and not one level.
   - [x] All plants from all worlds and the ones for gems, choosing 7 plants for each level, and lawn mowers. Plants for real money, seed packets and mints are left out too.
   - [x] Waves with flags like in hard levels, and levels at night, with graves, with water or with cold winds.
   - [x] All zombies of all worlds, and levels that go from world to world, with their own tiles and clothes.
   - [x] Plant food, for the AI and for a person.
   - [x] The special tiles of each world, ambushes, dinosaurs, and portals in Modern Day.
   - [x] Special levels: conveyor belts, Last Stand, given plants, limits and extra goals.
   - [x] Letting the AI send off lawn mowers, fire the plants that need a click, and dig to swap plants.

## Training machine

A Windows laptop with an Intel Core Ultra 7 356H, 32 GB of RAM and integrated graphics only. Don't assume an NVIDIA GPU or CUDA.
