"""What each special zombie can do. Every zombie has its own small file in checks/zombie_abilities."""
import sys; sys.path.insert(0,'.')
import importlib.util
from pathlib import Path
import numpy as np
from simulation.attributes import LEVEL_WORLDS,SHARED
from simulation import challenges
from simulation.challenges import CHALLENGES
from simulation.elements import ELEMENTS
from simulation.game import *

def ok(name,good): print('ok  ' if good else 'FAIL',name)
KINDS=ELEMENTS|CHALLENGES

class Lawn:
    """An endless level in the world of a zombie, without zombies of its own, and with every plant and enough sun."""
    def __init__(self,world,jam=None,tide=None,seed=0,elements=None):
        share,challenges.SPECIAL_LEVELS=challenges.SPECIAL_LEVELS,0
        g=self.game=Game(5,9,np.random.default_rng(seed),world); challenges.SPECIAL_LEVELS=share; g.choose(0); g.start(); g.chosen=list(range(len(g.plant_names)))
        g.spawns,g.next_spawn,g.winds,g.waves=[{'time':99999,'zombie':'basic'}],0,[],[{'time':0,'flag':False}]
        g.graves,g.rising_graves,g.next_tides={},[],[]; g.level['sky_sun_amount']=0
        if 'jams' in g.level: g.level['jams']=[{'time':0,'jam':jam or 'eight_bit'}]
        if 'water' in g.level: g.tide=tide if tide is not None else 0; g.tide_line=7
        # Only these special things of the worlds, as {name: what the level says about it}
        for name in KINDS: g.level.pop(name,None)
        g.level.pop('ambushes',None); g.tiles,g.ground,g.elements={},{},[]
        for name,data in (elements or {}).items():
            g.level[name]=data; g.elements.append(KINDS[name])
            if KINDS[name]['start']: KINDS[name]['start'](g)
        g.sun=9999
    def add(self,name,row=2,x=None): return self.game.add_zombie(name,row,x,summoned=False)
    # Without the check for free tiles, so that plants can also stand in water
    def put(self,row,col,name): return self.game.put(row,col,self.game.plant_names.index(name))
    def run(self,seconds):
        for _ in range(round(seconds*10)): self.game.tick()
    def names(self): return sorted(z.name for z in self.game.zombies)

if __name__=='__main__':
    types,here=load_attributes('zombies'),Path(__file__).parent
    for path in sorted((here/'zombie_abilities').glob('*.py')):
        spec=importlib.util.spec_from_file_location(path.stem,path); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        module.check(lambda name,good: ok(f'{path.stem}: {name}',good),lambda **options: Lawn(types[path.stem]['world'],**options))
    # What holds for all of them
    ok('every zombie belongs to a world and has some health',all(s['world'] in (SHARED,*LEVEL_WORLDS) and s['max_health']>0 for s in types.values()))
    for name,stats in types.items():
        # A whole game with it among all kinds of plants must not crash, also when it is hit by everything they have
        world=LEVEL_WORLDS[0] if stats['world']==SHARED else stats['world']
        lawn=Lawn(world,jam='rap'); g=lawn.game; r=np.random.default_rng(1)
        for i in range(30):
            row,col,plant=int(r.integers(5)),int(r.integers(7)),int(r.integers(len(g.plant_names)))
            if g.fits(row,col,plant): g.recharge[plant]=0; g.sun=9999; g.place(row,col,plant)
        for row in range(5): lawn.add(name,row)
        lawn.run(40)
        if g.status not in (PLAYING,LOST,WON): ok(f'{name} plays a whole game',False)
    ok(f'all {len(types)} kinds of zombies play among random plants',True)
