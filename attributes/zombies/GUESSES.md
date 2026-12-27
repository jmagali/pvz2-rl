# Guesses in the zombie stats and rules

Health, walking speed, damage and most of the abilities come from plantsvszombies.wiki.gg, and where that had nothing, from plantsvszombies.fandom.com. Everything below is stated in neither. The numbers themselves are at the top of the file of each zombie in `simulation/zombie_rules/`.

## All zombies
- `share`: counted from the wave tables of the levels on the wiki. Rare zombies that a table never lists got a small number.
- `from`: how far a level has to be before a zombie can come. So are how many kinds of special zombies a level has, and that they get more common during it.
- Jurassic Rally, Rally Cowboy and the others like them eat 1.5 times as fast. The wiki only says that they eat faster.
- Gargantuars need 1.5 seconds for a blow, Gargantuar Prime half of that. Imps land in the third column.
- Mowers clear special zombies like all others.
- What stops a zombie (ice, a stun) also stops what it does. The wiki says so for only some of them.

## Ancient Egypt
- Ra Zombie: stands still for 1 second for each sun and waits 5 seconds. The AI collects sun at once, so he takes one that was just made. A person has 2.5 seconds to pick a sun up first.
- Camel Zombies: walk 0.8 cells apart.
- Tomb Raiser Zombie: first throw after 3 seconds, then every 8.

## Pirate Seas
- Barrel Roller Zombie: his barrel breaks 3 seconds after he is gone.
- Imp Cannon: explodes after 5 shots, into 6 imps. The wiki says "eventually" and "a shower".
- Zombie Parrot: needs 1 second for each flight.

## Wild West
- Pianist Zombie: cowboys change rows every 5 seconds.
- Poncho Zombie: the poncho falls off after 60 damage, and 4 of 9 have a grate.
- Zombie Bull and Rodeo Legend Zombie: the rider flies 4 cells.

## Far Future
- Shield Zombie: his field is on after 3 seconds for the first time.
- Mecha-Football Zombie: pushes once a second.
- Gargantuar Prime: the laser reaches 5 tiles.

## Dark Ages
- Jester Zombie: goes on spinning for 1 second after a projectile.
- Zombie King: makes a knight every 4 seconds, up to 4 cells away.

## Big Wave Beach
- Fisherman Zombie: casts his line every 5 seconds.
- Zombies are as fast in water as on land, apart from surfers.

## Frostbite Caves
- Hunter Zombie: throws every 3 seconds.
- Dodo Rider Zombie: glides over plants with 2000 health or more. The wiki names Wall-nut as an example.
- Troglobite: his blocks melt 10 seconds after he is gone.

## Lost City
- Excavator Zombie: digs for 1 second.
- Imp Porter: sets up the tent in the sixth column, because our game has no gold tiles of its own, and needs 2 seconds. How often plain, conehead and buckethead zombies come out of it.
- Lost Pilot Zombie: hangs in the air for 5 seconds.
- Turquoise Skull Zombie: 50 sun makes the beam 1 tile longer, and he waits 5 seconds between beams.

## Neon Mixtape Tour
- How long each kind of music plays, and which ones a level has.
- Punk Zombie: one kick a second.
- Breakdancer Zombie: kicks every 2 seconds, up to 0.8 cells away.
- Arcade Zombie: an 8-Bit Zombie every 6 seconds, and which one.

## Jurassic Marsh
- Jurassic Rockpuncher: 1.5 seconds between punches.
