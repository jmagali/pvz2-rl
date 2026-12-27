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
