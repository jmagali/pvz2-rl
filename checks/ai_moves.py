"""The moves of the AI that are not about placing plants: firing plants, sending off lawn mowers and digging."""
import sys; sys.path[:0]=['.','checks']
import numpy as np
from simulation import challenges
from simulation.environment import training_environemnt
from simulation.pieces import Grave
from zombies import Lawn
challenges.SPECIAL_LEVELS=0 # Only normal levels
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def new(world='wild_west',**options): l=Lawn(world,**options); e=training_environemnt(level='random'); e.reset(seed=1); e.game=l.game; l.game.auto_collect=True; return l,l.game,e
def moves(e,choice): m=e.action_masks()[1:e.first_choose_action].reshape(5,9,e.choices)[:,:,choice]; return {(int(r),int(c)) for r,c in zip(*np.nonzero(m))}
def do(e,row,col,choice): e.start_step(1+(row*9+col)*e.choices+choice%e.choices)
FIRE,AIM=-4,-3

l,g,e=new(); l.put(2,1,'coconutcannon'); l.put(0,1,'magnifyinggrass'); l.put(1,1,'peashooter'); g.sun=60; l.run(.1); ok('no shots without a target',not moves(e,FIRE))
z=l.add('buckethead',2,6); y=l.add('buckethead',0,6); l.run(.1); ok('the AI can fire at zombies in the row',moves(e,FIRE)=={(2,1),(0,1)} and not moves(e,AIM))
do(e,0,1,FIRE); l.run(1.5); ok('and does, for 50 sun',y.health==740 and g.sun<60 and moves(e,FIRE)=={(2,1)})
do(e,2,1,FIRE); l.run(1); o=e.get_observations(); ok('it sees that a plant is not loaded',not moves(e,FIRE) and o['plant_asleep_grid'][2,1]==1 and not o['plant_asleep_grid'][1,1])
l,g,e=new(); l.put(2,1,'magnifyinggrass'); g.graves[2,5]=Grave(2,5); g.graves[3,5]=Grave(3,5); g.sun=500; l.run(.1); ok('it can also fire at graves',moves(e,FIRE)=={(2,1)})
l,g,e=new(); l.put(0,0,'bananalauncher'); l.put(4,0,'bananalauncher'); l.run(.1); ok('no target, no banana',not moves(e,AIM)); z=l.add('buckethead',3,6.2); z.stunned=999; l.run(.1); a=moves(e,AIM)
ok(f'it can aim at the tiles around a zombie {sorted(a)}',{(3,5),(3,6),(3,7)}<=a and {r for r,c in a}=={3} and len(a)<=4 and not moves(e,FIRE))
do(e,3,6,AIM); l.run(1.2); ok('it hits, and only one of the two is used',z.health==90 and len([p for p in g.plants if p.timer>0])==1); do(e,3,6,AIM); l.run(1.2); ok('then the other one',not moves(e,AIM) and z.health<=0)
g.graves[1,4]=Grave(1,4); [setattr(p,'timer',0) for p in g.plants]; l.run(.1); ok('and at graves',moves(e,AIM)=={(1,3),(1,4),(1,5)})
