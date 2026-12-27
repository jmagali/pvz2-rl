"""What makes special levels special. Every kind has its own small file in checks/level_types."""
import sys; sys.path[:0]=['.','checks']
import importlib.util
from pathlib import Path
import numpy as np
from simulation.attributes import LEVEL_WORLDS,load_attributes
from simulation.challenges import CHALLENGES,SPECIAL_LEVELS
from simulation.environment import WAIT,training_environemnt
from simulation.levels import random_level
from zombies import Lawn

def ok(name,good): print('ok  ' if good else 'FAIL',name)

types=load_attributes('zombies')
made={kind:[random_level(np.random.default_rng(seed),types,world=LEVEL_WORLDS[seed%11],challenge=kind) for seed in range(66)] for kind in CHALLENGES}
for path in sorted((Path(__file__).parent/'level_types').glob('*.py')):
    spec=importlib.util.spec_from_file_location(path.stem,path); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    module.check(lambda name,good: ok(f'{path.stem}: {name}',good),lambda elements: Lawn('ancient_egypt',elements=elements),made)
ok('asking for a kind gives exactly that, in every world',all([k for k in CHALLENGES if k in level]==[kind] for kind,levels in made.items() for level in levels if kind!='quick_kills'))
levels=[random_level(np.random.default_rng(seed),types,world=LEVEL_WORLDS[seed%11]) for seed in range(1100)]
has=[[k for k in CHALLENGES if k in level] for level in levels]; share=sum(map(bool,has))/len(has)
ok(f'most levels are normal: {share:.0%} are special',abs(share-SPECIAL_LEVELS)<.05)
ok(f'{sum(len(h)==2 for h in has)} have two, which fit together',all(len(h)<3 and not any(b in (CHALLENGES[a]['excludes'] or ()) for a in h for b in h) for h in has))
ok('all kinds come',{k for h in has for k in h}==set(CHALLENGES))
# Whole games with random moves
r,good=np.random.default_rng(0),True
for i,kind in enumerate(CHALLENGES):
    e=training_environemnt(level=kind); o,_=e.reset(seed=i)
    while True:
        g=e.game; good&=all(0<=v.min() and v.max()<=1 for v in o.values() if v.size) and len(g.belt or ())<=7
        m=np.flatnonzero(e.action_masks()); o,_,end,cut,_=e.step(int(r.choice(m)) if m[0] or r.random()<.5 else WAIT)
        if end or cut: break
ok('random games of every kind work',good)
