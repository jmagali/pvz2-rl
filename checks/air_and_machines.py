"""Blover, E.M.Peach and Tile Turnip."""
import sys; sys.path[:0]=['.','checks']
from simulation import challenges
from simulation.game import *
from simulation.pieces import Grave,Tile
from zombies import Lawn
challenges.SPECIAL_LEVELS=0 # Only normal levels
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def lawn(world='far_future',**options): l=Lawn(world,**options); return l,l.game,l.game.plant_names.index

l,g,n=lawn(); air=[l.add(name,r,6) for r,name in enumerate(('jetpack','disco_jetpack','balloon','bug','seagull'))]; ground=[l.add('gargantuar_prime',2,7),l.add('basic',1,5)]
thrown=l.add('modern_imp',3,8); g.throw(thrown,3,3,2); carried=l.add('basic',4,8); g.throw(carried,4,5,2,height=0)
g.place(0,0,n('blover')); l.run(.1); ok('Blover blows away all that fly or are thrown, and nobody else',g.zombies==ground+[carried]); ok('it is used up',g.grid[0][0] is None and g.planted[n('blover')]==1)
l,g,n=lawn('lost_city'); z=l.add('lost_pilot',2); a=z.flying; g.place(0,0,n('blover')); l.run(.2); ok('Lost Pilots only fall down',a and not z.flying and z.flight is None and z in g.zombies)
l,g,n=lawn('big_wave_beach'); z=l.add('surfer',2,8); l.run(.1); g.place(0,0,n('blover')); l.run(.1); ok('Surfers are not in the air',z in g.zombies)

l,g,n=lawn(); near,far,corner,plain,cold,held=l.add('robo_cone',2,6),l.add('robo_cone',2,8.2),l.add('robo_cone',0,6.3),l.add('basic',1,5),l.add('mecha_football',3,5),l.add('disco_tron',4,4.2)
cold.chilled=999; held.stunned=30; x=near.x; g.place(2,4,n('empeach')); l.run(.1)
ok('E.M.Peach switches off machines in 5 x 5 tiles without the corners',near.stunned>=99 and not far.stunned and not corner.stunned and not plain.stunned)
ok('twice as long for slow ones, and no longer for ones that already stand still',cold.stunned>=199 and held.stunned<=30); l.run(5); ok('they stand still',near.x==x and not g.plants)
l,g,n=lawn(); z=l.add('shield_zombie',2,6); l.run(4); a=z.gear; g.place(2,4,n('empeach')); l.run(.2); ok('it also switches off the force field',a>0 and z.gear==0)
