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

def mows(e): return e.action_masks()[e.first_mower_action:-1].tolist()
l,g,e=new(); l.run(.1); ok('no mower for an empty row',not any(mows(e))); z=l.add('basic',3,7); z.stunned=999; w=l.add('basic',1,9.6); w.stunned=999; l.run(.1); ok('one with a zombie on the lawn',mows(e)==[False,False,False,True,False])
e.start_step(e.first_mower_action+3); l.run(.1); ok('it starts, and only once',g.mowers[3].moving and not any(mows(e))); l.run(6); ok('and clears the row',z not in g.zombies and w in g.zombies and g.mowers[3] is None and e.get_observations()['mowers'].tolist()==[1,1,1,0,1])
import torch; from learning.model import PlantModel,to_layers
o=torch.from_numpy(to_layers(e.get_observations()))[None]; m=PlantModel(o.shape[1],e.choices); torch.nn.init.normal_(m.mower_scores[-1].weight); every=torch.ones(1,e.action_space.n,dtype=torch.bool)
a,_=m(o,every); mower=slice(e.first_mower_action,e.first_mower_action+5);
ok('the network scores each mower on its own',a.shape[1]==e.action_space.n and a[0,mower].std()>0)

def bring(g,*names): g.chosen=[g.plant_names.index(n) for n in names]; g.recharge=[0]*len(g.plant_names)
l,g,e=new(); n=g.plant_names.index; l.put(0,0,'sunflower'); p=l.put(1,0,'sunflower'); l.put(2,0,'repeater'); bring(g,'sunflower','repeater','cherrybomb'); g.sun=199
ok('it can only dig where it has the sun for another kind of plant',moves(e,0)=={(2,0)}); g.sun=200; ok('with more sun it can swap more',moves(e,0)=={(0,0),(1,0),(2,0)} and g.grid[1][0] is p)
g.recharge[n('repeater')]=5; ok('but not while that one recharges',moves(e,0)=={(2,0)}); g.recharge[n('repeater')]=0
do(e,0,0,0); ok('it digs, and then has to plant first',g.grid[0][0] is None and g.sun==200 and not moves(e,0)); do(e,0,0,n('repeater')+1); g.sun=999; g.recharge=[0]*len(g.recharge); ok('after that it can dig again',g.grid[0][0].type==n('repeater') and moves(e,0)=={(0,0),(1,0),(2,0)})
from simulation.challenges import CHALLENGES
g.level['max_plants']=3; g.elements.append(CHALLENGES['max_plants']); ok('also when there may be no more plants',(1,0) in moves(e,0) and not moves(e,n('repeater')+1)); do(e,1,0,0); ok('and then the other one fits',(1,0) in moves(e,n('repeater')+1))
g.endangered=[g.grid[2][0]]; e.has_dug=False; ok('never an endangered plant',(2,0) not in moves(e,0) and (0,0) in moves(e,0))
