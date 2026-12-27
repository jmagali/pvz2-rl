# Notes on hard levels, graves, water and cold winds (plantsvszombies.wiki.gg)

(G) marks a guess: the wiki does not state it.

## Zombies
Basic 190 health, Conehead 560, Buckethead 1290, Knight 1790, Brickhead 2390, Gargantuar 3600, Flag zombie 190, Imp 190.
"Basic" speed (basic, cone, bucket, flag): 5.0 seconds per tile = 0.2 tiles a second. Eating damage per second: not stated.

## Zombies per wave (counted from the wave tables; our game only has basic, cone and bucket)
Hard levels, late in their world:
- Ancient Egypt 24: 4 4 14 5 2 3 5 3 5 20 (10 waves, 1 flag, 65 zombies: 30 plain, 9 cone, 5 bucket, 21 special)
- Wild West 24: 1 2 3 4 1 1 3 3 9 1 3 4 5 4 8 4 5 15 (18 waves, flags at 9 and 18, 76: 36 plain, 14 cone, 3 bucket, 23 special)
- Dark Ages 18: 1 2 3 2 3 1 5 9 4 3 6 5 4 6 5 7 (16 waves, flags at 8 and 16, 66: 19 plain, 24 cone, 2 bucket, 5 knight, 16 special)
- Frostbite 28: 4 3 2 5 4 7 8 3 7 5 6 8 (12 waves, 1 flag, 62: 1 plain, 9 cone, 7 bucket, 2 gargantuar, 9 imp, 34 special)
- Lost City 30: 2 1 3 2 4 4 3 4 5 9 (10 waves, flags at 5 and 10, 37)
- Neon 30: 1 2 4 9 3 5 3 7 5 6 7 12 (12 waves, flags at 4, 8 and 12, 64: 5 plain, 6 cone, 7 bucket, 3 gargantuar, 43 special)
- Jurassic 30: 1 4 9 5 2 9 7 10 9 8 9 16 (12 waves, flags at 3, 6, 9 and 12, 89: 12 plain, 18 cone, 6 bucket, 28 imp, 3 gargantuar, 22 special)
- Modern Day 41: 1 3 2 2 3 2 3 4 4 4 4 6 (12 waves, flags at 6 and 12, 38: 10 plain, 3 cone, 1 bucket, 3 brick, 3 gargantuar, 18 special)
- Big Wave Beach 30: 20 waves, flags at 5, 10, 15 and 20. Two readings of its last wave differ: about 17 zombies with 5 gargantuars, or 10 with 1.
Easier levels:
- Pirate Seas 23 and 2: 1 1 1 2 1 3 3 4 5 11 (10 waves, 1 flag, 32: 18 plain, 5 cone, 9 special)
- Wild West 2: 1 1 2 1 2 2 3 2 5 8 (10 waves, 1 flag, 27: 15 plain, 5 cone, 2 bucket, 5 special)
Patterns: 10 to 20 waves. A flag wave is about 2 to 3 times the waves around it, and the last wave is a flag wave and the largest. Early waves are 1 to 4 zombies. All zombies of a wave come at about the same time. Special zombies are usually at least as strong as coneheads.
Seconds between waves, seconds before the first wave, and whether the next wave comes early when the last one is nearly dead: not stated anywhere.

## Graves
700 health. Block straight shots, which damage them; lobbed shots go over them. Nothing can be planted on them except Grave Buster. Plants shoot at them too (stated for Dusk Lobber, Melon-pult and Lightning Reed). 3 to 10 at the start (Ancient Egypt 24: 8, Dark Ages 18: 8). Which columns: not stated.
In Dark Ages new ones appear during the level (Night 18: 6 more in wave 6 and 6 more in wave 13), and in "Necromancy!" ambushes zombies come out of the graves (Night 18: 4 or 5 zombies in waves 7 and 14).

## Water (Big Wave Beach)
Each level has a tide line: the furthest column the water can reach, counted from the right. Day 1: 5 columns, always. Day 30: 7 columns.
The tide changes per wave. Day 30, columns under water per wave (G: that the "tide level" means this): 7 7 7 1 1 1 3 6 5 4 6 6 1 1 1 6 4 7 5 5.
When the tide comes in, plants without a Lily Pad on those tiles are wiped out at once. Nothing can be planted in water without a Lily Pad, except plants that can swim (Tangle Kelp, Guacodile, Rotobaga, Ghost Pepper).
"Low Tide!" ambush: zombies come up in random lanes on the wet sand when the water goes back. Speed of zombies in water: not stated.

## Cold winds (Frostbite Caves)
From the pages Frostbite Caves, Frozen block, Hot Potato, Pepper-pult, Fire Peashooter, Snapdragon and four levels. There is no page about the wind itself.
- "Chilling winds appear randomly during the level, partially freezing plants and they can eventually leave the plant completely encased in a frozen block."
- Winds per level: Day 14 (15 waves): wave 5 rows 1 and 5, wave 8 rows 1 and 5, wave 10 rows 2 and 4, wave 14 rows 1, 2, 4 and 5. Day 28 (12 waves): waves 5 and 6 rows 1 and 4, waves 8 and 9 rows 2 and 3, wave 11 rows 1 and 5. Some levels have none.
- The user remembers it differently from these tables: every wind hits all plants on the lawn that are not immune, and it doesn't slow them down but only freezes them in stages. Our game does that. `WIND_ROWS` in `simulation/levels.py` switches to rows like in the tables.
- A frozen plant does nothing until its block is gone. A block has 600 health (cracks at 120, 240, 360, 450 and 540). Other plants free it by attacking it, fire plants melt it over time, and Hot Potato melts it. A plant that makes sun gives its sun right after it is freed.
- Immune: Hot Potato, Pepper-pult, Fire Peashooter, Snapdragon.
- Warming: Pepper-pult and Fire Peashooter give off heat every 6 s that "gradually thaws frozen or chilled plants in a 3x3 area". Snapdragon also warms plants in 3x3. Lava Guava can bring warmth to plants too.
- Hot Potato: sun 0, recharge 10, toughness 300, single use. Melts the ice block it is planted on in 2.5 s and frees what is inside. It can't prevent freezing. Winds never hurt fire plants.
- Not stated: whether a wind hits the whole row, whether there is a warning, how many winds it takes until a plant is frozen solid, whether frost goes away by itself, whether zombies can eat a frozen plant, whether zombies feel the wind, and how much one pulse of heat melts.
