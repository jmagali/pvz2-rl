# Levels go from world to world, and only have what belongs to their world
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.attributes import LEVEL_WORLDS,load_attributes
from simulation.environment import training_environemnt
from simulation.game import Game
def ok(name,good): print('ok  ' if good else 'FAIL',name)

e=training_environemnt(level='random'); seen=[]
for _ in range(23): e.reset(); seen.append(e.game.world)
ok('new games go through all worlds in order, starting in Ancient Egypt',seen==[LEVEL_WORLDS[i%11] for i in range(23)])
ok('that is the order of the real game',LEVEL_WORLDS==('ancient_egypt','pirate_seas','wild_west','far_future','dark_ages','big_wave_beach','frostbite_caves','lost_city','neon_mixtape_tour','jurassic_marsh','modern_day'))
seen=[]
for s in range(2_000_000,2_000_300): e.reset(seed=s); seen.append(e.game.world)
ok('the 300 test levels have 27 or 28 of every world',{seen.count(w) for w in LEVEL_WORLDS}<={27,28})
a=e.reset(seed=5)[0]; e.reset(); b=e.reset(seed=5)[0]; ok('the same seed gives the same level again',all((a[k]==b[k]).all() for k in a))
e=training_environemnt(level='wild_west'); worlds=set()
for _ in range(12): e.reset(); worlds.add(e.game.world)
ok('a world as the level stays in that world',worlds=={'wild_west'})

types=load_attributes('zombies'); info=load_attributes('worlds'); right=True; features={}
for i in range(550):
    g=Game(5,9,np.random.default_rng(i),'random',LEVEL_WORLDS[i%11])
    right&=all(types[s['zombie']]['world'] in ('shared',g.world) for s in g.spawns)
    features.setdefault(g.world,set()).update({'night','graves','water','wind','jams'}&set(g.level))
ok('zombies only come to their own world',right)
ok(f'and so do night, graves, water, cold winds and jams',{w:f for w,f in features.items() if f}=={'ancient_egypt':{'graves'},'dark_ages':{'night','graves'},'big_wave_beach':{'water'},'frostbite_caves':{'wind'},'neon_mixtape_tour':{'jams'}})
g=Game(5,9,np.random.default_rng(0)); ok('level_1 is in no world',g.world is None and g.zombie_types['basic']['speed']==.2)
g=Game(5,9,np.random.default_rng(0),'jurassic_marsh'); ok('zombies in Jurassic Marsh are faster and bite harder',g.zombie_types['basic']['speed']>.26 and g.zombie_types['basic']['damage_per_second']==150)
g=Game(5,9,np.random.default_rng(0),'frostbite_caves'); g.choose(0); g.start(); z=g.add_zombie('basic',0); g.freeze(z,5); ok('zombies in Frostbite Caves can not be frozen, only chilled',not z.frozen and z.chilled==50)
g=Game(5,9,np.random.default_rng(0),'neon_mixtape_tour'); g.choose(0); g.start(); z=g.add_zombie('conehead',0); b=g.add_zombie('basic',1); speeds={}
for jam in ('punk','pop','rap'): g.level['jams']=[{'time':0,'jam':jam}]; speeds[jam]=round(g.speed_of(z),2),round(g.speed_of(b),2)
ok(f'music changes the speed of zombies, but not of plain ones {speeds}',speeds=={'punk':(.3,.2),'pop':(.16,.2),'rap':(.2,.2)})
