# Plant notes (level 1, international, from plantsvszombies.wiki.gg)

The plan the plants were built from. `attributes/plants/GUESSES.md` lists what is still a guess in the game.

(G) marks a guess or an interpretation: the wiki does not state it. Everything else was read on the plant's wiki page.
All plants: recharge 5 s and toughness 300 unless noted. Sun = cost. "Every n s" = attack interval. Where the wiki gives a range (2.85-3 s) use the middle, rounded to 0.1 s.
No upgrades. The first list was made before our game had plant food, flying zombies, machines and ice, so it leaves out those parts.
JSON key = name in lower case without spaces or punctuation (`akee`, like the existing `bonkchoy` and `iceberglettuce`).

Added later, when our game had machines, flying zombies and power tiles:
- magnifyinggrass (far_future): sun 50. Waits for a click, which costs 50 sun: 550 to the first zombie in its lane. Graves and others that stop shots stop it too. No reload time is given (G: 0.5 s). Plant food: 300 a second to the first zombie for 3 s, and 0.15 s longer for each plant that makes sun.
- blover (far_future): sun 50. Used up at once: blows away all zombies in the air, also thrown and swinging ones and the passenger of a Bug Zombie (G). Lost Pilots only fall down. No plant food effect.
- empeach (far_future): sun 25, recharge 25. Used up at once: stops all machines in 5x5 without the corners for 10 s, and 20 s if they are slowed. Doesn't start again for ones that already stand still. Machines: Zombie Bull, Rodeo Legend, Shield Zombie, Bug Bot Imp, Robo-Cone, Disco-tron 3000, Mecha-Football and Gargantuar Prime. No plant food effect.
- tileturnip (far_future): recharge 10. Used up at once and leaves a power tile, also under a plant. The first is free, then 250, 500 and so on up to 8000. More than 9900 isn't possible, so 7 in a level. Not on power tiles, gold tiles, mold or endangered plants. Doesn't work under water. No plant food effect.
- bananalauncher (big_wave_beach): sun 500. Waits for a click and then a target anywhere: 1200 to a 3x1 area (G: in one row), every 20 s. Nothing stops it. Not in a minecart. Plant food: four bananas at random zombies, and then it reloads.

## Group A: players_house, wild_west, far_future (12)
- potatomine (players_house): sun 25, recharge 20. Arms in 14 s, then explodes when a zombie touches it: 1800 to all zombies on its tile, used up. Zombies can eat it before it is armed.
- cabbagepult (players_house): sun 100. Lobbed, 40, every 3 s.
- splitpea: sun 125. Peas of 20 forward and backward in its own lane, twice as many backward as forward. Every 1.4 s (G: Chinese version).  Each side only fires when a zombie is on that side (G).
- chilibean: sun 50, recharge 20. Does nothing until bitten: the biting zombie dies (G: also our strongest ones), it is used up, and gas stuns other zombies nearby for 7.5 s (G: 3x3 area).
- peapod: sun 125. 20 per pea, every 1.4 s (G). Planting another on the same tile adds a head, up to 5; one pea per head. Same sun cost and recharge each time. Health refilled when a head is added (G).
- lightningreed: sun 125. Every 1.4 s hits the nearest zombie in its own lane or the lanes next to it, ahead of it (G), for 10, then arcs on to others close by for 10 each, 3 zombies in total. Arc reaches 2 cells (G). Instant, no projectile.
- melonpult: sun 325. Lobbed, 80 plus 40 splash in 3x3, every 2.9 s.
- tallnut: sun 125, recharge 20, toughness 8000.
- wintermelon: sun 500. Like melonpult (80 + 40 splash, 2.9 s (G)), and chills everything it hits for 10 s: moves and eats at half speed. Fire cancels the chill.
- laserbean: sun 200. Every 2.8 s hits every zombie in its lane ahead of it for 40, instantly.
- citron: sun 350. Straight, 800 to one zombie, every 9.5 s. Holds its shot until there is a zombie. Loaded when planted (G: no).
- infinut: sun 75, recharge 15, toughness 2000. Back to full health after 15 s without being damaged.

## Group B: dark_ages, big_wave_beach, frostbite_caves, lost_city (16)
- sunshroom: sun 25. Makes 25 sun every 34 s when small, 50 after 18 s of age, 75 after 72 s of age (G: 18 and 72 both count from planting).
- puffshroom: sun 0, toughness 150. Straight, 20, every 1.4 s (G), only reaches 3 tiles ahead. Disappears after 60 s.
- fumeshroom: sun 125. 40 to every zombie on its own tile and the 4 tiles ahead, every 2.4 s.
- sunbean: sun 50, recharge 20, toughness 50. Used up when eaten. The zombie that ate it then drops 0.2 sun for every point of damage it takes, at most 300 sun per zombie, in multiples of 5.
- magnetshroom: sun 100, recharge 15. Pulls the metal off one zombie in range (bucket: leaves a basic zombie with at most 190 health), then needs 10 s for the next. Range 5 rows by 7 columns: 2 rows up and down, 3 columns each side (G).
- bowlingbulb: sun 200. Fires every 2.1 s at a zombie in its lane: three bulbs of 40, 120 and 180 damage, thrown in that order, each back 4 s after it was thrown; the next loaded one is used. A bulb that hits bounces on to a zombie in a neighbouring lane further ahead (G: up to 3 zombies in total, full damage each).
- guacodile: sun 125. Straight, 20, every 1.8 s. When a zombie bites it, it rushes down its lane to the right biting every zombie it passes for 150 (G: once per 0.5 s per zombie, speed 3 cells/s), and is gone. Can be planted in water without a Lily Pad, but then does not shoot.
- pepperpult: sun 200, recharge 20. Lobbed, 50 plus 10 splash in 3x3, every 2.9 s. Its fire melts ice and chill.
- chardguard: sun 75, recharge 15, toughness 1500. When a zombie is right in front of it (G: within 1 tile) it throws all zombies directly in front, in its lane, back 3.125 tiles. Three times, then it is only a wall.
- stunion: sun 25, recharge 20. When a zombie gets close it is used up: gas in its tile and the tile ahead (1x2) stuns for 12 s.
- rotobaga: sun 150. Every 1.4 s fires along the four diagonals, 10 damage, three projectiles per direction (G: as one shot of 3 x 10), only in directions that have a zombie. Can be planted in water without a Lily Pad.
- redstinger: sun 150. Depends on the column. Left three: 2 petals of 30 every 2 s, toughness 300. Middle three: 1 petal of 15 every 2 s, toughness 900. Right three: does not shoot, toughness 1500.
- akee: sun 175. Lobbed, 60 to the first zombie, then bounces to the next zombie in the same lane if within 5 tiles, 10 less each time, at most 3 bounces (4 zombies). Every 2.9 s.
- endurian: sun 100, recharge 15, toughness 3000. Every zombie eating it takes 20 every second.
- stallia: sun 0, recharge 20. Used up when a zombie touches it: slows all zombies in 3x3 for 12 s (G: half speed, like chill, but not cancelled by fire).
- goldleaf: sun 80, recharge 50. Used up at once: turns its tile into a gold tile for the rest of the level. A plant on a gold tile gives 50 sun when it is planted and 50 every 20 s while it stands there. Not on a tile that is gold already.

## Group C: neon_mixtape_tour, jurassic_marsh, modern_day (16)
- phatbeet: sun 150. Every 1 s, 15 to all zombies in 3x3 around it; every 5th time 45 (wiki: from roughly the 4th to 6th).
- celerystalker: sun 50, recharge 15, toughness 1200. Hidden: zombies walk over it and cannot eat it (G). Hits zombies that have passed it, from behind, for 100 every 0.5 s (G: those whose whole body is past the middle of its tile, up to the end of the tile to the left). While it is up, zombies coming from the right can eat it. Hides again after 3 s without a target.
- thymewarp: sun 100, recharge 90. Used up at once: every zombie on the lawn goes back to the right edge and is healed to its full health (wiki: armour is not restored, so heal the 190 body only).
- garlic: sun 50, recharge 20, toughness 600. A zombie that bites it is stunned briefly (G: 1 s) and then moves to the lane above or below (G: at random). One bite costs the Garlic what eating for that moment normally costs (G).
- sporeshroom: sun 150. Lobbed, 50, every 2.9 s (G). When its spore kills a zombie, a new Spore-shroom appears on that tile if it is empty and can be planted on.
- intensivecarrot: sun 100, recharge 20. Can only be planted on an empty tile where a plant was defeated: brings that plant back with half its health, in its first stage. Not for single-use plants, and not after something else was planted there.
- primalpeashooter: sun 175. Straight, 50, every 2.9 s. Stuns 0.5 s, and half of the time pushes the zombie back 1 tile (then it is not stunned).
- primalwallnut: sun 75, toughness 4000.
- perfumeshroom: sun 150, recharge 30. Used up at once. Charms all dinosaurs in its lane, until they leave. It can only be brought to levels with dinosaurs (`needs` in its stats).
- primalsunflower: sun 75. 75 sun every 34 s. Suns for a person: 75 must not lose anything to rounding.
- primalpotatomine: sun 50, recharge 25. Arms in 5 s, then on contact 2400 to all zombies in 3x3, used up.
- moonflower: sun 50, recharge 10. 25 sun every 34 s plus 25 for each shadow plant next to it, at most 100. Powers shadow plants in 3x3 around it. Shadow plants: moonflower itself (G: counts for sun, not for power), nightshade, shadowshroom, dusklobber, grimrose.
- nightshade: sun 75. Slaps zombies right in front of it (G: within 1 tile) for 200 every 4 s, three times in all, one leaf each. With power it also throws leaves straight down its lane for 100 (G: every 4 s, same leaves) and leaves grow back, one every 5 s, up to 3.
- shadowshroom: sun 50, recharge 10. Used up when eaten: that zombie is poisoned, 30 damage a second for 30 s. With power, when a poisoned zombie dies the poison spreads to zombies close by (G: 3x3, for the time that was left).
- dusklobber: sun 150, recharge 10. Lobbed, 30 plus 25 splash in 3x3, every 2.9 s, in its lane. With power also in the lanes next to it.
- grimrose: sun 75, recharge 20. Drags the strongest zombie in its lane into the ground (killed), then disappears. With power up to 3 (G: 2 s apart). Waits if the lane is empty (G). Zombies eating it do not stop it.

## Group D: gem_plants (14)
- squash: sun 50, recharge 20. When a zombie is on its tile or one tile ahead or behind (behind goes first), it jumps on it: 1800 to all zombies on that tile. Used up.
- jalapeno: sun 125, recharge 35. Explodes shortly after planting (G: 1 s, like Cherry Bomb here): 1800 to its whole lane, melts ice. Used up.
- hypnoshroom: sun 125, recharge 20. The zombie that eats it changes sides at full body health: it walks to the right and fights zombies. Used up.
- peanut: sun 150, recharge 15, toughness 4000. Straight, 20, every 1.3 s; half as often once it has lost 2000 health.
- homingthistle: sun 250, recharge 15. Every 1.9 s one homing shot of 40 at the zombie closest to the house, in any lane. Passes over obstacles.
- ghostpepper: sun 75, recharge 15. Zombies walk through it and cannot eat it. Hurts every zombie in a 4x1 area around it (G: own tile, one behind, two ahead) for 30 every 0.5 s. 10 s after it first hurt one it explodes: 450 in 3x3. Can be planted in water without a Lily Pad.
- sweetpotato: sun 150, recharge 20, toughness 4000. Pulls zombies from the lanes above and below into its own lane, when they are on the tile right in front of it (1x3 strip).
- sapfling: sun 75. Lobbed, no damage, every 2.9 s, at the first zombie in its lane: leaves a puddle on that tile for 7 s that halves the speed of zombies on it.
- firepeashooter: sun 175. Straight, 40, every 1.4 s. Melts ice and chill.
- hurrikale: sun 100, recharge 15. Used up at once: pushes all zombies in its lane back up to 5 tiles over 3 s, then they are chilled for 8 s.
- lavaguava: sun 75, recharge 15. When a zombie touches it: 200 in 3x3, used up, and its tile is covered in lava for 12 s: nothing can be planted there, and zombies on it take damage (G: 20 every second).
- shrinkingviolet: sun 50, recharge 15. Used up when a zombie touches it: all zombies in 3x3 are shrunk for good. They stand still for 2 s, take double damage from then on, and eat half as fast. Zombies that are frozen, stunned or buttered are not affected.
- electriccurrant: sun 150, recharge 10, toughness 200. Hits zombies on its own tile for 48 every 1.5 s. Two of them in the same row or column make a fence between them: 40 every second to every zombie in between. Hit zombies are pushed back 0.5 tiles (G: only by its own burst, once per burst).
- kiwibeast: sun 175, recharge 15, toughness 2000. Every 2 s hurts all zombies around it: 40 on its own tile (G: and zombies eating it), 50 in 3x3 after it has lost 300 health, 70 in 5x5 after 1000. When it grows, zombies eating it are pushed back 1 tile.

## With graves (ancient_egypt)
- gravebuster: sun 0, recharge 10. Only on a grave, eats it in 4 s, then both are gone. Zombies can eat it meanwhile.

## With water (big_wave_beach)
- lilypad: sun 25. Only on water or on sand the tide can reach. Other plants go on top of it. Not on top: potatomine, celerystalker, primalpotatomine, tanglekelp. Zombies can eat it only when there is water under it, and only when nothing stands on it (G).
- tanglekelp: sun 25, recharge 20. Only in water, without a Lily Pad. Pulls the first zombie that touches it under (killed), used up. Disappears when the tide leaves its tile.

## With cold winds (frostbite_caves)
- hotpotato: sun 0, recharge 10, toughness 300. Only on a plant in a block of ice. Melts it in 2.5 s and frees the plant, used up. It can't prevent freezing. More in levels.md.
