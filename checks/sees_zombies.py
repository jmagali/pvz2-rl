"""What the AI sees of the special zombies and the worlds."""
import sys; sys.path[:0]=['.','checks']
import numpy as np
from simulation.attributes import LEVEL_WORLDS
from simulation.environment import MAX_ZOMBIE_HEALTH, training_environemnt
from learning.model import to_layers
from zombies import ok

e=training_environemnt(level='random'); worlds=[]
for seed in range(11): o,_=e.reset(seed=seed); worlds.append(int(o['world'].argmax())); assert o['world'].sum()==1
ok('the world, which is another one for every game',worlds==list(range(11)))
def look(world,name,x=6.5,**state):
    e.reset(seed=LEVEL_WORLDS.index(world)); g=e.game; g.choose(0); g.start(); z=g.add_zombie(name,2,x)
    for key,value in state.items(): setattr(z,key,value)
    return e.get_observations()
def shown(o): return {name.split('_')[1] for name in o if name.startswith('zombie_') and name.endswith('_grid') and name[7:-5] in ('flying','submerged','guard','crush','thing') and o[name][2,6]}
ok('which zombies fly',shown(look('far_future','jetpack'))=={'flying'})
ok('which ones dive',shown(look('big_wave_beach','snorkel',submerged=True))=={'submerged'})
ok('which ones stop shots',shown(look('dark_ages','jester'))==shown(look('far_future','shield_zombie'))=={'guard'})
ok('which ones destroy plants without eating them',shown(look('ancient_egypt','explorer'))==shown(look('modern_day','modern_gargantuar'))=={'crush'})
ok('things that are pushed',shown(look('pirate_seas','barrel'))=={'thing'} and look('pirate_seas','barrel')['zombie_front'][2]==1)
ok('nothing of that for plain zombies',shown(look('modern_day','basic'))==set())
a,b=look('modern_day','basic'),look('jurassic_marsh','jurassic_gargantuar'); ok('how strong they are',0<a['zombie_health_grid'][2,6]<.2 and b['zombie_health_grid'][2,6]==1)
ok('and how fast',look('wild_west','chicken')['zombie_speed_grid'][2,6]==1 and abs(a['zombie_speed_grid'][2,6]-.1)<1e-6)
o=look('neon_mixtape_tour','basic'); ok('which music is playing',o['jam'].sum()==1 and look('modern_day','basic')['jam'].sum()==0)
near=lambda name,health: float(look('modern_day',name,health=health)['zombie_health_grid'][2,6])**2*MAX_ZOMBIE_HEALTH
whole=near('basic',190); ok('health only in rough steps',whole==near('basic',130) and abs(near('basic',120)/whole-2/3)<1e-4 and abs(near('basic',1)/whole-1/3)<1e-4)
ok('stronger zombies still look stronger when they are hurt as much',near('buckethead',400)>near('conehead',100)>near('basic',1))
e.reset(seed=5); g=e.game; coming=lambda: [n for n,i in e.zombie_numbers.items() if e.get_observations()['zombies_coming'][i]]
before=coming(); ok('which kinds come, but not how many',set(before)=={s['zombie'] for s in g.spawns} and len(before)<len(g.spawns))
g.next_spawn=len(g.spawns); ok('and that stays the same during the level, like in what a person remembers',coming()==before); g.choose(0); g.start(); o=look('neon_mixtape_tour','basic')
ok('and the network gets all of it',to_layers(o).shape[1:]==(5,9) and np.isfinite(to_layers(o)).all())
