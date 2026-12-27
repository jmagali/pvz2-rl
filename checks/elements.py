"""What the special things of the worlds do. Every one has its own small file in checks/world_elements."""
import sys; sys.path[:0]=['.','checks']
import importlib.util,random
from pathlib import Path
import numpy as np
from simulation.attributes import LEVEL_WORLDS,load_attributes
from simulation.elements import ELEMENTS
from simulation.environment import WAIT,training_environemnt
from simulation.game import *
from simulation.levels import random_level
from simulation.pieces import CLOSED_TILES,TILES
from zombies import Lawn

def ok(name,good): print('ok  ' if good else 'FAIL',name)

types,worlds=load_attributes('zombies'),load_attributes('worlds')
levels={world:[random_level(np.random.default_rng(seed),types,world=world) for seed in range(300)] for world in LEVEL_WORLDS}
for path in sorted((Path(__file__).parent/'world_elements').glob('*.py')):
    spec=importlib.util.spec_from_file_location(path.stem,path); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    module.check(lambda name,good: ok(f'{path.stem}: {name}',good),Lawn,levels)
right=True
for world,made in levels.items():
    for name,chance in worlds[world].get('elements',{}).items():
        if name in ELEMENTS: share=sum(name in level for level in made)/300; right&=abs(share-chance)<.1
    right&=all(name in worlds[world].get('elements',{}) for level in made for name in ELEMENTS if name in level)
ok('every world has its own elements, as often as worlds.json says',right)
ok('every ambush is announced and has zombies',all({(a['time'],a['kind']) for a in l.get('ambushes',[]) if a['kind']!='necromancy'}=={(s['time'],s['ambush']) for s in l['spawns'] if 'ambush' in s} for made in levels.values() for l in made))
old=[sum(len(l['spawns']) for l in made)/300 for made in levels.values()]
ok(f'levels still have about 30 to 95 zombies: {min(old):.0f} to {max(old):.0f} on average',all(28<=len(l['spawns'])<=115 for made in levels.values() for l in made))

# Whole games with random moves
r,seen,good=np.random.default_rng(0),set(),True
for seed in range(22):
    env=training_environemnt(level='random'); obs,_=env.reset(seed=seed); g=env.game
    while True:
        m=np.flatnonzero(env.action_masks()); a=int(r.choice(m)) if m[0] or r.random()<.5 else WAIT; g.sun=max(g.sun,200)
        obs,_,end,cut,_=env.step(a)
        seen|={t.kind for t in g.tiles.values()}
        good&=all(0<=v.min() and v.max()<=1 for v in obs.values() if v.size)
        good&=all(g.grid[p.row][p.col] is p for p in g.plants) and all(g.grid[row][col] is None for (row,col),t in g.tiles.items() if t.kind in CLOSED_TILES)
        if end or cut: break
ok(f'random games in all worlds work, with {len(seen)} of {len(TILES)} kinds of tiles',good)
