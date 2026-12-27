import numpy as np
from simulation.challenges.conveyor import INTERVAL,coming
from simulation.environment import training_environemnt
from simulation.pieces import BELT_SIZE
def check(ok,make,play):
    lawn=make({'conveyor':[{'wave':0,'plants':{'peashooter':[50,2]}},{'wave':2,'plants':{'wallnut':[100,None]}}]}); g=lawn.game; n=g.plant_names.index; p=n('peashooter'); g.sun=0
    g.waves=[{'time':0,'flag':False},{'time':500,'flag':False}]; lawn.run(5*INTERVAL); ok('it brings plants up to their limit',g.belt==[p,p])
    ok('they cost no sun and do not recharge',g.place(0,0,p) and g.place(1,0,p) and g.sun==0 and not g.recharge[p] and g.belt==[]); lawn.run(3*INTERVAL); ok('the ones on the lawn count too',g.belt==[])
    g.remove(0,0); lawn.run(INTERVAL); ok('another comes when one is gone',g.belt==[p]); ok('only what is on the belt can be planted',not g.can_place(3,3,n('wallnut')))
    g.waves=[{'time':0,'flag':False}]*2; lawn.run(20*INTERVAL); ok('later waves bring other plants, until the belt is full',set(coming(g))=={n('wallnut')} and len(g.belt)==BELT_SIZE)
    e=training_environemnt(level='conveyor'); o,_=e.reset(seed=4); g=e.game; allowed=e.action_masks()[1:e.first_choose_action].reshape(45,-1).any(0)[1:e.number_of_plants+1]
    ok('nothing to choose, and the AI can plant exactly what is on the belt',g.status=='playing' and set(np.flatnonzero(allowed))<=set(g.belt) and set(np.flatnonzero(o['chosen']))==set(g.belt))
    from simulation.attributes import load_attributes
    P=load_attributes('plants'); fights=lambda names: any(any(k.startswith('damage') and v for k,v in P[n].items()) and not P[n].get('fuse_time') and not P[n].get('manual') for n in names)
    ok('every belt brings something that hurts zombies',all(fights({n for part in belt for n in part['plants']}) for belts in load_attributes('challenges/conveyor').values() for belt in belts))
    ok('and so does every given set without a choice',all(s['choice'] or fights(s['plants']) for sets in load_attributes('challenges/locked').values() for s in sets))
