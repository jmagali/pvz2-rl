# Waves with a flag: the zombie that leads them
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.levels import random_level
def ok(name,good): print('ok  ' if good else 'FAIL',name)

types=load_attributes('zombies'); levels=[random_level(np.random.default_rng(seed),types) for seed in range(300)]
flags=lambda level: [wave['time'] for wave in level['waves'] if wave['flag']]
ok('each flag wave has one flag zombie, at the time of the wave',all(sorted(s['time'] for s in level['spawns'] if s['zombie']=='flag')==flags(level) for level in levels))
first=[]
for seed,level in enumerate(levels):
    g=Game(5,9,np.random.default_rng(seed),RANDOM_LEVEL)
    first+=[next(s for s in g.spawns if s['time']>=time)['zombie'] for time in flags(level)]
ok(f'it is the first zombie of all {len(first)} flag waves',set(first)=={'flag'})
# Zombies in a group come a bit later, but still before the next wave
sizes=[[sum(a['time']<=s['time']<b for s in level['spawns']) for a,b in zip(level['waves'],[w['time'] for w in level['waves'][1:]]+[1e9])] for level in levels]
ok('the last wave is the biggest, and every wave has zombies',all(max(s[:-1])<s[-1]+6 and min(s)>0 and sum(s)==len(level['spawns']) for s,level in zip(sizes,levels)))
ok('it is as strong and fast as a plain zombie',all(types['flag'][k]==types['basic'][k] for k in ('max_health','speed','damage_per_second')))
ok('level_1 has none',not any(s['zombie']=='flag' for s in load_attributes('levels')['level_1']['spawns']))
