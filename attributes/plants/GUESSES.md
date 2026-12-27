# Guesses in the plant stats and rules

The numbers come from the level 1 stats on plantsvszombies.wiki.gg. Everything below is not stated there. Projectile speeds are guesses for every plant.

## Ancient Egypt and Pirate Seas
- Repeater, Threepeater, Spikerock: how often they attack.
- Cherry Bomb: explodes 1 second after planting.
- Coconut Cannon: loaded when planted.
- Grave Buster: when something else destroys the grave first, it stays until its 4 seconds are over. Digging it up saves the grave.
- Lightning Reed, Split Pea and Pea Pod: only the first one is stated to attack graves. The other two do the same as other plants that shoot (see graves in `CLAUDE.md`).

## Player's House, Wild West and Far Future
- Split Pea: shoots every 1.4 s, and each side only when a zombie is on that side.
- Chili Bean: kills any zombie on its first bite. Its gas covers 3 x 3 cells.
- Pea Pod: shoots every 1.4 s, all heads at once. A new head also restores its health.
- Lightning Reed: only aims ahead. The lightning jumps up to 2 cells further, in any direction.
- Winter Melon: throws every 2.9 s.
- Citron: has to load for 9.5 s after planting.
- Infi-nut: back to full health at once after 15 s without damage.

## Water
- Zombies walk through water as fast as on land, and lawn mowers drive through it.
- How often the tide changes follows the only level whose numbers are known, day 30. We assume that its numbers are the columns under water.
- Before the first wave, the tide is the same as in that wave. After that it changes at the time of a wave, all at once.
- Plants that the water takes don't count as eaten, so Intensive Carrot can't bring them back.
- Lily Pad: zombies can only eat it while nothing stands on it. Intensive Carrot can't bring it back.
- Tangle Kelp: a zombie touches it once its front is on the same tile.
- Water washes away sap and lava, so Sap-fling does nothing there. Gold tiles stay, and Gold Leaf can also go on a Lily Pad. The plant on that pad then gives sun, but the pad alone doesn't.
- Spore-shroom doesn't spread to water, only to dry tiles and Lily Pads. Intensive Carrot only brings a plant back in water if that plant can swim.

## Cold winds
- Time stands still for a plant in ice: it doesn't grow, load or run out of time, and gold under it gives no sun.
- A plant in ice doesn't help others: no power from Moonflower, no fence from Electric Currant, and Sweet Potato pulls nothing.
- A new head on a Pea Pod keeps its frost. A Pea Pod in ice can't get one.
- Digging up a plant takes its ice along.
- Pepper-pult, Fire Peashooter and Snapdragon: one pulse of heat takes away one stage of frost, or a third of the health of the ice. The wiki only says every 6 s for the first two, so Snapdragon doing the same is a guess. The first pulse comes 6 s after planting.
- Cherry Bomb and Jalapeno: immune, because all fire plants are. The wiki doesn't mention them, and only says of Lava Guava that it can bring warmth. That their explosions end all frost and ice in their area is a guess.
- Hot Potato: melts the ice evenly over its 2.5 s, also when the ice was damaged already. It is used up as well when something else breaks the ice first. Zombies bite it before the ice, so several of them can stop it.
- Banana Launcher: the banana is in the air for 1 s, and its 3 tiles lie in one row.
- Blover: Bug Zombies take their passenger along. Zombies that only slide over the ground when they are moved, such as those of a Bot Swarm, are not in the air.
- Tile Turnip: it also can't go on planks, carts, graves and tiles with ice. The wiki only names power tiles, gold tiles, mold and endangered plants.
- Magnifying Grass: half a second between two shots, and how fast they fly. Its shots count for the limit of levels where only so much sun can be spent.

## Dark Ages, Big Wave Beach, Frostbite Caves and Lost City
- Sun-shroom: its first sun comes 34 s after planting. It has grown by then, so it never makes its smallest sun of 25.
- Puff-shroom: shoots every 1.4 s.
- Sun Bean: sun drops for every 25 damage. A second bean on the same zombie adds nothing.
- Magnet-shroom: reaches 2 rows up and down and 3 tiles to each side, and takes the closest bucket.
- Bowling Bulb: its three bulbs always go in turn. Each hits up to 3 zombies, always further to the right.
- Guacodile: runs at 3 tiles a second, and bites each zombie once. In water it still does that, and on a Lily Pad it also shoots.
- Chard Guard: waits at least 1 s between throws, and reacts to zombies within 1 tile.
- Stunion: goes off when a zombie is within half a tile.
- Rotobaga: shoots every 1.4 s.
- A.K.E.E.: only bounces to zombies further to the right.
- Stallia: fire doesn't end its slowness.
- Gold Leaf: also gives sun for single-use plants, unless they are used up at once.

## Neon Mixtape Tour, Jurassic Marsh and Modern Day
- Phat Beet: every 5th beat is the strong one. The count waits while no zombie is near.
- Celery Stalker: hits every 0.5 s, all zombies whose whole body has passed its middle and that are at most one tile further. Zombies can't eat it while it hides.
- Thyme Warp: heals 190 health at most, because armour doesn't come back. Ice and poison stay.
- Garlic: the zombie goes to a random neighbouring row and is stunned there for 1 second.
- Spore-shroom: throws every 2.9 s. A new one can shoot right away.
- Intensive Carrot: only brings back plants that zombies ate, not ones that were dug up.
- Moonflower: all 8 tiles around it count as next to it.
- Nightshade: reaches one tile ahead and prefers slapping to throwing. Its leaves are gone after three attacks without power.
- Shadow-shroom: poisons the zombie that takes the last bite. Spread poison can spread again.
- Dusk Lobber: with power, only throws into rows that have a zombie ahead.
- Grimrose: waits while its row is empty, and takes 2 s between zombies.

## Gem plants
- Squash: jumps at once.
- Jalapeno: explodes 1 second after planting.
- Hypno-shroom: the zombie keeps the armour it still has.
- Ghost Pepper: reaches one tile behind and two ahead. Once started it counts down, also without zombies.
- Sweet Potato: never pulls a zombie away from another Sweet Potato in the same column.
- Hurrikale: also moves frozen and stunned zombies.
- Lava Guava: the lava does 20 damage a second, and doesn't melt ice.
- Shrinking Violet: standing still for 2 s works like a stun.
- Electric Currant: every burst pushes zombies back half a tile. The fence only reaches the tiles in between, at any distance.
- Kiwibeast: at each growth, only zombies that eat it at that moment are pushed back.

## Plant food
The numbers come from the plants' pages on the wiki, see `docs/plant_food.md`. These are guesses:
- Nothing can hurt a plant while its effect lasts, or stop it. The wiki only says so for Spikeweed.
- A plant in ice, under an octopus or turned into a sheep can't be fed.
- Plant food that a zombie leaves is picked up at once, also for a person.
- How long most effects take, when the wiki gives only the total damage: Repeater 3 s, Bloomerang 3.2 s, Bonk Choy 2.5 s, Red Stinger 3 s, and 1 to 2 s for the ones that shoot a few big things.
- Zombies are pulled in by Spikeweed and Spikerock, and pushed back by Fume-shroom, at 2 cells per second.
- What is thrown at a zombie always hits it, 0.8 s later.
- Fume-shroom reaches its whole row, and Magnet-shroom only its usual area.
- Homing Thistle shoots 10 needles. The wiki gives a number only for the Chinese version.
- Rotobaga shoots 15 in all, not 15 in each direction.
- Tangle Kelp only takes zombies that are in the water, and does 1800 damage to Gargantuars.
- Guacodile throws zombies back 1 tile, and its two copies do as much damage as when it rushes itself.
- Endurian's bigger spikes do twice the damage, and Red Stinger slows for 3 s.
- Citron and Coconut Cannon have to load again after it. The ball of Citron and the coconut roll at 4 cells per second.
- Hypno-shroom's Gargantuar has no imp to throw.
- Infi-nut's force field stands on the right edge of its tile, and stays when the plant is gone.
- The burning ground of Lava Guava only does damage. That it also warms plants in Frostbite Caves is left out.
- Some shots, such as those of Peashooter, also come when there is no zombie.
