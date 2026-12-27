# Adding all worlds: where this stands

Written on 2026-12-26, when the work was paused halfway. Branch: `feat/all-worlds`, started from `main` at `4a414f4`. Read this first, then `CLAUDE.md`. Delete this folder when everything is done, apart from anything worth moving to `CLAUDE.md`.

## What the user asked for

> I want you to spin up a subagent for each of the following tasks:
> - Including every single plant from all worlds (premiums excluded, gem plants are okay). If the plants rely on manual controls, they can be removed.
> - For some random levels maybe including grave spawning and water (those levels allow grave digger and seaweed and lilypads)
> - Increasing the step count for each model to reflect the increase in training data
> - Increasing level difficulty. Make sure that zombie spawn rates and numbers reflect those of harder levels in the game.
>
> For each new plant, make a new commit. Even the water and graves can be broken up into smaller pieces for a different subagent and committed that way.

## Done

- [x] Research: `PLANTS.md` (61 plants, with exact rules) and `LEVELS.md` (waves of hard levels, zombies, graves, water). Everything the wiki doesn't state is marked (G) for guess. No need to look these up again.
- [x] Plant stats split into one file per world in `attributes/plants/`. Tested: 30 full random games give exactly the same observations, masks and rewards as `main`.
- [x] Test scripts saved in `checks/`.

No new plant, grave, water or difficulty change has been built yet.

## To do, in this order

1. [ ] **Split the drawings.** Move the plant drawing functions out of `renderer.py` into a package `plant_models/`: one module with shared helpers (`draw_eyes`, `draw_stem`, `draw_pea_head`, `draw_flower_head`, colours) and one module per world with its own `MODELS` dictionary. No change in how anything looks.
2. [ ] **Plant chooser for about 80 plants.** `choice_cards` fits 18 now. Needs smaller cards, names on hover, and scrolling or a tab per world. Keep `choice_cards(screen, game)` returning `{plant number: box}`, because the checks use it. The upcoming zombies and the Start button must stay visible.
3. [ ] **Harder levels** (`levels.py`). Can be done side by side with 1 and 2. Waves instead of random times: 10 to 20 waves, 1 to 4 flags, about 30 to 95 zombies, the last wave is a flag wave and the largest. Put `"waves": [{"time", "flag"}]` in the level next to `"spawns"`, because graves and tides need it. No new zombie types: coneheads and bucketheads stand in for special zombies and gargantuars. Speed in `zombies.json` from 0.185 to 0.2 (own commit). `level_1` stays easy.
4. [x] **Engine for special plants** (see below), before any plants, so that several subagents can add plants at once.
5. [ ] **Graves**, in separate commits: graves on the lawn, graves that appear during a level and zombies coming out of them, Grave Buster.
6. [ ] **Water**, in separate commits: water tiles and tide, Lily Pad, Tangle Kelp.
7. [ ] **The other 58 plants**, one commit each. Four subagents side by side, using groups A to D in `PLANTS.md`, each with its own git worktree and branch, merged into this branch afterwards.
8. [ ] **Difficulty again** with all plants: a simple player should not win nearly everything, and an untrained model should win very little (it was 7% with 16 plants).
9. [ ] **Step count** (`DEFAULT_STEPS` in `ppo.py`, 3 million now). Measure steps per second with the finished game first. Plants go from 16 to 77, so something like 10 million is a reasonable start. Report how long a run takes.
10. [ ] Update `CLAUDE.md` (counts, action numbers, guesses), run everything in `checks/`, push, and give the user a pull request link. The `gh` tool isn't installed.

## Decisions already made

- Left out because a player has to tap them: Magnifying Grass, Banana Launcher. Coconut Cannon stays: the user already plays with it, and the AI can't bring it.
- Left out because they would do nothing in our game: Blover (flying zombies), E.M.Peach (machines), Tile Turnip (Plant Food), Hot Potato (ice blocks). This follows what the user said about the grave remover. The user was told and may still want them.
- Gem plants are the 14 the wiki lists at 100 gems. Plants for real money, seed packets and mints are left out.
- Grave Buster only on levels with graves; Lily Pad and Tangle Kelp only on levels with water. `action_masks` has to follow that.
- Observations and actions change shape, so all existing models stop fitting. That is expected.

## Engine design (step 4)

`game.py` handles plants with flags from the JSON files now. 60 more special cases there would be unreadable and cause merge conflicts, so:

- Move the small classes and units (`Plant`, `Zombie`, `Projectile`, `Sun`, `Blast`, `Mower`, `to_ticks`, tick constants) to their own module, and import them in `game.py` so that `from game import ...` keeps working. That avoids a circular import for the next point.
- A package `plant_rules/` with one module per world. Each has `RULES = {"chilibean": {"bitten": function}}`, merged into the plant's stats. Simple plants need only JSON. Hooks: `placed`, `act` (timer reached 0), `stepped_on` (returns whether it handled the zombie), `bitten`, `hit` (a projectile hit a zombie), `can_place`.
- Shared parts to build first, because more than one group needs them:
  - all damage goes through `Game._damage` (`_punch` doesn't yet), for double damage and Sun Bean
  - zombies: stun next to ice and butter, half speed (chill is cancelled by fire, sap and Stallia aren't), poison, push back, move to another lane
  - zombies on our side in a list of their own (`allies`: Hypno-shroom, Perfume-shroom), so they don't count for aiming, winning, losing or the reward
  - projectiles that fly backwards, diagonally or only a few cells
  - plants that arm first and explode on contact, plants with a limited life, and a general `count` on `Plant` for heads, leaves and charges
  - which plants a level allows, and on which tiles a plant can stand
- Observations to add once, for everyone: the `count` of a plant, plants that aren't ready, slowed zombies, allies, graves, water now and water later, gold tiles.
- Suns for a person come in pieces of 50 (`sun_amount // 50`), which loses sun for Primal Sunflower (75) and Moonflower (25). Fix that first.
- Speed matters: training runs millions of ticks. Compare `checks/speed.py` before and after.

## Warning about training

77 plants make about 3,600 actions and roughly 250 layers of observations. More steps may not be enough. If runs struggle, let the model choose between its 7 seed slots (45 x 8 moves) and describe each slot's plant to the network, instead of having a move for every plant. The user has been told this but hasn't decided.

## Rules for subagents

Give each one this list, `PLANTS.md` or `LEVELS.md`, and its own worktree:

- Work only in your own worktree, never in the user's folder. Don't push, don't merge into `main`, don't change commits you didn't make, don't delete files you didn't create.
- One commit per plant or feature, finished and working on its own, with the attribution line the session gives for commits.
- No full training. Short checks only, never saving into `models/`. At most 4 processor threads each, and checks side by side, about a minute long.
- Guesses are marked as guesses in `CLAUDE.md` and in the report.
- Match the code around it: short comments in plain language, no new dependencies, CRLF line endings, flat shapes with cute eyes and no mouths. Look at a screenshot of everything that is drawn.
- Before each commit: `check_env`, tests with exact numbers for the new rules, and the scripts in `checks/`.
- Report commits, real test results, every guess, and what was left out.

## Checks

Run from the main folder of the repo with the Python in `venv/`. Set `SDL_VIDEODRIVER=dummy` for anything with a window.

| Script | What it does |
|---|---|
| `rules.py`, `rules2.py`, `rules3.py` | Rules of the current plants and lawn mowers. Prints ok or FAIL. |
| `engine.py` | The shared mechanics that plant rules use, such as chill, poison and zombies on our side. |
| `clicks.py`, `click3.py <folder>`, `hover.py` | Clicks, keys, the cannon and picking up sun. "started" in `clicks.py` is False now and then because of timing. |
| `each.py "<label>"` | `check_env`, random games, the window and a tiny training run. Writes `models/` in the current folder, so run it from a copy of the code. |
| `same_env.py <code folder> <output file>` | A fingerprint of 30 random games. Run it for two versions and compare, to prove that nothing changed. |
| `simple_player.py <fewest> <most>` | How often a simple scripted player and an untrained model win on levels with this many zombies, such as `30 95`. Sets `ZOMBIES` in `levels.py`. 30 or more. |
| `speed.py <threads>` | Training steps per second. |

The rules scripts use plant numbers 0 to 7 (Peashooter to Twin Sunflower). Adding Potato Mine and Cabbage-pult to `players_house.json` shifts those, so switch them to names then.
