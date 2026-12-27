# The plants from Dark Ages, Big Wave Beach, Frostbite Caves and Lost City
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.pieces import Zombie
N={n:i for i,n in enumerate(load_attributes('plants'))}
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def new(*zombies,seed=0):
    g=Game(5,9,np.random.default_rng(seed)); g.choose(0); g.start(); g.chosen=list(N.values())
    g.spawns=[{'time':9999,'zombie':'basic'}]; g.next_spawn=0; g.level['sky_sun_interval']=9999; g.zombies=list(zombies); return g
def put(g,row,col,name): g.sun=9999; g.recharge=[0]*len(N); assert g.place(row,col,N[name]),name; return g.grid[row][col]
def run(g,seconds): [g.tick() for _ in range(round(seconds*10))]
# A zombie that doesn't walk away, to count the damage exactly
def B(row,x,name='buckethead',health=1290,still=True): return Zombie(name,row,x,health,stunned=99999 if still else 0)
lost=lambda *zombies: [round(1290-z.health,6) for z in zombies]
near=lambda a,b: abs(a-b)<1e-6
def stats(name,sun,recharge,health):
    s=PLANT_DEFAULTS|load_attributes('plants')[name]; ok(f'{name}: {sun} sun, {recharge} s, {health} health',(s['sun_cost'],s['seed_recharge_time'],s['max_health'])==(sun,recharge,health))

stats('sunshroom',25,5,300)
g=new(); p=put(g,2,2,'sunshroom'); size=lambda: (g.look(p),g.sun_from(p)); made=[]; seen={}
for i in range(1100):
    before=g.sun; g.tick(); seen.setdefault(size(),round(g.age(p),1))
    if g.sun>before: made.append((g.sun-before,round(g.seconds)))
ok(f'sun-shroom: grows at 18 and 72 s of age, worth 25, 50 and 75 sun {seen}',seen=={(0,25):.1,(1,50):18,(2,75):72})
ok(f'and makes sun every 34 s {made}',made==[(50,34),(50,68),(75,102)])
