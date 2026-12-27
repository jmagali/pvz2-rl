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
for person in (False,True):
    e=night[1+person]; g=e.game; g.auto_collect=not person; g.choose(N.index('wallnut')); g.start(); start=g.sun; [g.tick() for _ in range(300)]
    ok('no sun falls from the sky'+(' for a person' if person else ''),g.sun==start and not g.suns)
e=night[4]; g=e.game; g.choose(N.index('sunshroom')); g.start(); g.spawns=[{'time':9999,'zombie':'basic'}]; g.place(0,0,N.index('sunshroom')); s=g.sun; [g.tick() for _ in range(345)]; ok(f'Sun-shroom makes sun at night: {g.sun-s}',g.sun>s)

# Training plays more levels at night than the tests do
import ppo; from simulation import levels; from simulation.game import load_attributes
def made(share,number=2000): return [levels.random_level(np.random.default_rng(s),load_attributes('zombies'),night_share=share) for s in range(number)]
usual,more=made(levels.NIGHT_SHARE),made(ppo.TRAINING_NIGHT_SHARE)
part=lambda group,key: sum(key in l for l in group)/len(group)
ok(f'nights: {part(usual,"night"):.0%} usually, {part(more,"night"):.0%} in training',abs(part(usual,'night')-levels.NIGHT_SHARE)<.03 and abs(part(more,'night')-ppo.TRAINING_NIGHT_SHARE)<.03)
mix=[[part([l for l in group if 'night' not in l],key) for key in ('water','graves','wind')] for group in (usual,more)]
ok(f'the day levels keep their mix of water, graves and wind {np.round(mix,2).tolist()}',np.abs(np.subtract(*mix)).max()<.05)
seen=[]; real=ppo.Games
class Stop(Exception): pass
def games(envs,seed): seen.extend(e.night_share for e in envs); raise Stop
ppo.Games=games
try: ppo.train(level='random',seed=1,number_of_games=3)
except Stop: pass
ppo.Games=real; ok('only the training games get them',seen==[ppo.TRAINING_NIGHT_SHARE]*3 and training_environemnt(level='random').night_share==levels.NIGHT_SHARE)
