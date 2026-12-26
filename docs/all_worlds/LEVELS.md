# Notes on hard levels, graves and water (plantsvszombies.wiki.gg)

(G) marks a guess: the wiki does not state it.

## Zombies
Basic 190 health, Conehead 560, Buckethead 1290, Knight 1790, Brickhead 2390, Gargantuar 3600, Flag zombie 190, Imp 190.
"Basic" speed (basic, cone, bucket, flag): 5.0 seconds per tile = 0.2 tiles a second. Our zombies.json has 0.185, a placeholder. Eating damage per second: not stated.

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
- Big Wave Beach 30: 20 waves, flags at 5, 10, 15 and 20. Last wave about 17 zombies with 5 gargantuars.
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
