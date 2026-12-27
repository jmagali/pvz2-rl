# Notes on plant food (level 1, international, from plantsvszombies.wiki.gg)

Taken from the page Plant Food, the "Plant Food effect" part of the page of every plant, and the wave tables of 348 levels. (G) marks a guess: the wiki doesn't state it. The numbers are in `plant_food` in `attributes/plants/`, and what they do is in `simulation/plant_food/`.

## Getting and using it
- Glowing zombies leave it. The wave tables mark them: 1,200 in 4,324 waves, so 0.28 in a wave, or about 3.4 in a level. It goes from 0.20 in Jurassic Marsh to 0.37 in Far Future, see `food` in `attributes/worlds.json`.
- At most 3 can be kept. Upgrades that make this 4 or 5 are left out, like all upgrades.
- After most effects, a plant "returns to its initial state with full health".
- Left out: buying it with coins, and using it to recharge a seed packet at once (an upgrade from Wild West - Day 20).
- No effect: Grave Buster, Cherry Bomb, Jalapeno, Hurrikale, Hot Potato, Gold Leaf, Thyme Warp, Intensive Carrot and Perfume-shroom.

## Effects
- Peashooter: 60 peas in 2 s. Repeater: 90 peas, a second of rest, then a giant one of 600. Split Pea: both of those, one to each side. Pea Pod: 5 big peas of 400. Threepeater: 30 peas in each of three directions, two of which turn from straight ahead to up and down. Pea-nut: 60 peas, and 4000 armor.
- Sunflower 150 sun, Twin Sunflower 250, Primal Sunflower 225, Sun-shroom 225 and it grows up. Moonflower: its usual sun, and a shield of 1000.
- Armor: Wall-nut 8000, Tall-nut 12000, Primal Wall-nut 8000, Endurian 6000 with bigger spikes. Each absorbs one blow of a Gargantuar.
- Infi-nut: a force field over all rows that takes 10000 damage or 7 blows, and also stops flying zombies.
- Copies on random tiles: Potato Mine 2 and Primal Potato Mine 2 (all armed), Chili Bean 3, Celery Stalker 3. Lily Pad: on the 4 tiles around it, and the plant on it gets plant food too.
- Everyone on the lawn: Cabbage-pult 200, Kernel-pult 40 and butter for 8 s, Melon-pult and Winter Melon 4 volleys of 200 with 20 splash, Iceberg Lettuce freezes for 10 s, Stallia slows for 18 s, Spring Bean throws back 1.25 tiles, Shrinking Violet shrinks, Shadow-shroom poisons (900 at once for those that are poisoned already).
- Random or strongest targets: Pepper-pult 3 peppers of 10 and 300 in 3x3, Spore-shroom 3 of 1800, Dusk Lobber 4 of 10 and 300 in 3x3, Tangle Kelp drags 5 under, Grimrose takes the strongest (600 to Gargantuars and machines), Squash the two tiles with the most health and then its own, Homing Thistle needles of 240, Lightning Reed a cloud with 160 a second for 15 s, Sap-fling 20 puddles for 15 s.
- Its row: Snapdragon 1800 in the 3x3 tiles in front. Spikeweed 720 and Spikerock 1440 in 4.5 s, pulling zombies in. Laser Bean 1800. Citron takes everyone away, and does 2500 to the Gargantuar or machine that stops it. Coconut Cannon pushes everyone to the edge, 1200 in 3x3 there. Fume-shroom 1500 in 5 s and pushes back. Red Stinger 690 and slows. A.K.E.E. 450 in every row, 50 less after each of 3 bounces. Primal Peashooter 5 rocks of 100 that push everyone back. Fire Peashooter 8 times 225 in 3 s. Lava Guava 900 in 12 s. Garlic sends everyone to other rows, where they stand still for 7.5 s. Guacodile: two small copies rush down the row. Bowling Bulb: 3 bulbs of 600.
- Around it: Bloomerang 1280 in a plus shape (32 hits). Bonk Choy 1500 in 3x3. Phat Beet 400 in 3x3 and 200 around that. Kiwibeast grows up, 3 times 350 in 3x3. Ghost Pepper 1120 in 3.5 s in 4x3. Chard Guard gets its leaves back, 60 and a throw in 2x3. Stunion stuns 3x4 for 18 s. Sweet Potato attracts 4x3. Rotobaga: 15 of 70 along the diagonals. Magnet-shroom pulls up to 20 metal things, and throws each for 300.
- Puff-shroom: all of them shoot 15 a second for 2 s, and stay as long as new ones.
- Stronger from then on: Nightshade (three leaves of 600, then slaps of 600 and thrown leaves of 150), Electric Currant (80 instead of 48 and 40), Sun Bean (the zombie that eats it becomes 0.75 sun for each point of health), Hypno-shroom (the zombie that eats it becomes the Gargantuar of its world, on our side).
