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
- Perfume-shroom: its Raptor kicks 1 to 5 zombies off the lawn, chosen at random.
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
