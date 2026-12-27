# What the AI sees of the waves
import sys; sys.path.insert(0,'.')
from simulation.environment import *
from simulation.game import *
from learning.model import to_layers
def ok(name,good): print('ok  ' if good else 'FAIL',name)
NAMES=('level_progress','next_wave','next_wave_flag','next_flag')
def seen(e): o=e.get_observations(); return [round(float(o[n][0]),4) for n in NAMES]
e=training_environemnt(level='random'); e.reset(seed=1); g=e.game
ok('nothing while choosing plants',seen(e)==[0,0,0,0])
while g.status==CHOOSING: e.step(int(np.flatnonzero(e.action_masks())[0]))
g.waves=[{'time':21,'flag':False},{'time':35,'flag':True},{'time':49,'flag':False},{'time':63,'flag':True}]
def at(seconds): g.ticks=round(seconds*10); return seen(e)
ok(f'at the start: {at(0)}',at(0)==[0,.6,0,.5])
ok(f'just before a flag wave: {at(28)}',at(28)==[.375,.2,1,.125])
ok(f'when it comes, the next one counts: {at(35)}',at(35)==[.5,.4,0,.5])
ok(f'after the last wave: {at(63)}',at(63)==[1,1,0,1])
g.waves=[{'time':100,'flag':False}]; ok('a long wait, and no flags',at(0)==[0,1,0,1])

# Whole games: always within 0 and 1, and the network gets the same numbers
inside=same=True; waits=[]
for seed in range(4):
    for level in ('random','level_1'):
        e=training_environemnt(level=level); o,_=e.reset(seed=seed); r=np.random.default_rng(seed); done=False
        while not done:
            m=e.action_masks(); o,_,t,u,_=e.step(int(r.choice(np.flatnonzero(m))) if not m[0] else 0); done=t or u
            inside&=all(0<=v.min() and v.max()<=1 for v in o.values()); layers=to_layers(o)
            same&=all((layers[i-5]==o[n][0]).all() for i,n in enumerate(NAMES))
            if level=='random' and e.game.ticks and e.game.waves_come<len(e.game.waves): waits.append((e.game.waves[e.game.waves_come]['time']-e.game.seconds)/MAX_WAVE_WAIT)
ok('observations stay between 0 and 1',inside); ok('the network sees them in every cell',same); ok('no random level has a longer wait',max(waits)<=1)
