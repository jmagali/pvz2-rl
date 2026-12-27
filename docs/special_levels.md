# Notes on special levels (plantsvszombies.wiki.gg and plantsvszombies.fandom.com)

(G) marks a guess: the wiki doesn't state it. The numbers of levels were counted from the 372 level pages, without those for bosses. 195 of them are normal levels. 23 have two objectives. In our game 40% of the levels are special and 13% of those have two objectives. (G): that they mix in these shares in every world, and which kinds can come together.

In the real game, breaking a rule loses the level. Where a limit can only be broken by planting (few plants, little sun), our game doesn't allow that planting instead (G).

## Special Delivery (`conveyor`, 30 levels)
- No sun and nothing to choose. A conveyor belt brings plants, and which ones changes with the waves. 24 levels have a table with how common each plant is and how many of it there can be. Plants on the lawn count for that, and "none more come until one is removed". They are in `attributes/challenges/conveyor.json`. Where the wiki only lists the plants, they are equally common (G). Left out: levels whose only attacker is a plant that our game or the AI doesn't have, because nobody could win them.
- (G): a plant every 9 seconds, 2 at the start, and room for 7 on the belt. Planting at random wins about 1 in 10 of our levels with this. Plants on the belt count for the limit too.

## Save Our Seeds (`endangered`, 26 levels)
- 1 to 5 plants stand on the lawn from the start, on striped tiles. The level is lost when one is gone, also when a Potato Mine explodes. Which plants: `attributes/challenges/endangered.json`.
- (G): where they stand, which is random in columns 3 to 5, and further left when there is water. The wiki only gives a few, mostly the fifth column. They can't be dug up, and Puff-shrooms don't go away by themselves.

## Flowers (`flowers`, 21 levels)
- "Don't let the zombies trample the flowers." The line is after column 1 (3 levels), 3 (4), 4 (4), 5 (4) or 6 (1). For the others the wiki doesn't say. The level is lost at once. Flying zombies don't trample them, and plants can be on both sides.
- (G): a zombie tramples them when the front half of its body is on the line. Things such as barrels, and zombies that a storm carries, don't.

## Last Stand (`last_stand`, 20 levels)
- "Plan your defense": 1500 to 3300 sun and 1 to 5 plant food at the start, no sun from the sky, and no plants that make sun or are free, apart from Hot Potato. The player plants first, without recharging, and then sends for the zombies. Digging up gives the sun back until then. The amounts are in `attributes/challenges/last_stand.json`. The 600 sun of Wild West - Day 14 are left out, because it has other rules.
- (G): plants that are used up at once, such as Cherry Bomb, wait until the zombies come. Seeds are ready at that moment. Zombies carry 30% as much plant food as usual ("Only selected levels" have any). No more than 3 plant food can be kept, like elsewhere in our game.

## Locked and Loaded (`locked`, 29 levels)
- All plants are given, or most of them and the player adds 2 (about 6 levels). The sets are in `attributes/challenges/locked.json`. Only sets with at least 3 plants of our game that can hurt zombies are used, and plants we don't have are left out. Modern Day gets the sets of other worlds (G).

## Smaller objectives
- `mold` (13): nothing can be planted on Dave's mold colonies. Mostly the two columns next to the house, also one or three. Left out: Far Future - Day 34, which has a pattern of tiles.
- `max_plants` (11): "Never have more than" 14 to 18 plants, mostly 15. Endangered plants count. (G): so do Lily Pads.
- `lose_limit` (9): "Don't lose more than" 1, 2, 5, 6 or 10 plants. (G): only what zombies and the water destroy counts, not plants that are used up or dug up.
- `spend_limit` (9): "Spend no more than" 1500 to 3500 sun. Left out: 500 in a very small level.
- `produce_sun` (16): "Produce at least" 1000 to 5000 sun. Left out: 6000 and 7500 in longer levels. (G): all sun that is collected counts, also from the sky, and it is checked when the last zombie is gone.
- `quick_kills` (5): defeat 10 zombies in 5 seconds, 20 in 30, 5 in 5, 8 in 10 or 20 in 8. (G): once at any time. A level only gets a goal that its last wave has enough zombies for.
- `no_mowers` (10): no lawn mowers.

## Left out
Levels that are games of their own: Sun Bombs, Dark Alchemy, Not OK Corral, Cannons Away, Beach Bowling, the Beghouled levels, Vasebreaker and Zombosses.
