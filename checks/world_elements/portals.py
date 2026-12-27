from simulation.elements.portals import ZOMBIES
def check(ok,Lawn,levels):
    lawn=Lawn('modern_day',elements={'portals':[{'time':1.0,'row':2,'col':5,'zombies':['surfer','surfer','octo']}]}); g=lawn.game; p=lawn.put(2,5,'wallnut'); g.spawns=[]; g.next_spawn=0
    lawn.run(.5); ok('nobody wins before the portal came',g.status=='playing' and p.col==5); lawn.run(1); ok('it moves the plant that is there to a free tile',p in g.plants and (p.row,p.col)!=(2,5) and g.grid[p.row][p.col] is p and g.tile_kind(2,5)=='portal' and not g.fits(2,5,0))
    lawn.run(9); ok('its zombies come out one by one, and it closes',sorted(z.name for z in g.zombies if z.summoned and z.name in('surfer','octo'))==['octo','surfer','surfer'] and all(z.row==2 for z in g.zombies) and not g.tiles and g.status=='playing')
    g.zombies.clear(); g._sort_zombies(); g.tick(); ok('then the level can be won',g.status=='won')
    lawn=Lawn('modern_day',elements={'portals':[{'time':1.0,'row':2,'col':5,'zombies':['octo']}]}); g=lawn.game; from simulation.pieces import Grave; g.graves[2,5]=Grave(2,5); lawn.run(5); ok('a grave keeps it closed',not g.tiles and not g.zombies)
    ok('all of their zombies exist',all(n in g.zombie_types for sets in ZOMBIES.values() for s in sets for n in s))
    lawn=Lawn('modern_day',elements={}); g=lawn.game; q=lawn.put(2,4,'wallnut'); lawn.add('mc_zomb',2,5.5); lawn.run(.5); ok('MC Zom-B needs no music outside Neon Mixtape Tour',q.health<q.max_health)
    made=[l for l in levels['modern_day'] if 'portals' in l]; ok('they come in the second half of the level',made and all(p['time']>=l['waves'][len(l['waves'])//2]['time'] for l in made for p in l['portals']) and max(len(l['portals']) for l in made)==6)
