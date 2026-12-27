# Night levels
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *; from simulation.environment import *; from simulation import levels
def ok(name,good): print('ok  ' if good else 'FAIL',name)
envs=[training_environemnt(level='random') for _ in range(400)]; [e.reset(seed=s) for s,e in enumerate(envs)]
night=[e for e in envs if 'night' in e.game.level]; day=[e for e in envs if 'night' not in e.game.level]
ok(f'about a quarter is at night: {len(night)} of 400',70<=len(night)<=130)
e=night[0]; g=e.game; N=g.plant_names
def brings(e): mask=e.action_masks()[e.first_choose_action:]; return {name for name,good in zip(e.game.plant_names,mask) if good}
ok('daytime sun plants stay at home',not brings(e)&{'sunflower','twinsunflower','primalsunflower'} and {'sunflower','twinsunflower','primalsunflower'}<=brings(day[0]))
ok('night plants that make sun can come',{'sunshroom','moonflower'}<=brings(e))
ok('and so can all other plants',{n for n in brings(day[0]) if not g.plant_types[N.index(n)]['needs']}-{n for n in brings(e)}=={'sunflower','twinsunflower','primalsunflower'})
ok('a person can not bring them either',not g.choose(N.index('sunflower')) and g.choose(N.index('sunshroom')))
ok('the AI sees that it is night',e.get_observations()['night'][0]==1 and day[0].get_observations()['night'][0]==0)
ok('night never comes with water, but does with graves',not any('water' in e.game.level for e in night) and any('graves' in e.game.level for e in night) and not any('water' in e.game.level and 'graves' in e.game.level for e in envs))
ok('graves only rise during the level at night',any(e.game.level['graves']['rising'] for e in night if 'graves' in e.game.level) and not any(e.game.level['graves']['rising'] for e in day if 'graves' in e.game.level))
for person in (False,True):
    e=night[1+person]; g=e.game; g.auto_collect=not person; g.choose(N.index('wallnut')); g.start(); start=g.sun; [g.tick() for _ in range(300)]
    ok('no sun falls from the sky'+(' for a person' if person else ''),g.sun==start and not g.suns)
e=night[4]; g=e.game; g.choose(N.index('sunshroom')); g.start(); g.spawns=[{'time':9999,'zombie':'basic'}]; g.place(0,0,N.index('sunshroom')); s=g.sun; [g.tick() for _ in range(345)]; ok(f'Sun-shroom makes sun at night: {g.sun-s}',g.sun>s)
