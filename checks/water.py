# Levels with water
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.environment import training_environemnt
from simulation.levels import TIDE_LINE,WATER_LEVELS,random_level
from simulation.pieces import Zombie
from learning.model import to_layers
N={n:i for i,n in enumerate(load_attributes('plants'))}
def G(*z,tides=(3,),line=5,seed=0):
    g=Game(5,9,np.random.default_rng(seed)); g.choose(0); g.start(); g.chosen=list(N.values()); g.spawns=[{'time':9999,'zombie':'basic'}]; g.next_spawn=0; g.zombies=list(z)
    g.level['water']={'tide_line':line,'tides':list(tides)}; g.tide,g.tide_line=tides[0],line; return g
def can(g,r,c,n): g.sun=9999; g.recharge=[0]*len(N); return g.can_place(r,c,N[n])
def put(g,r,c,n): assert can(g,r,c,n),n; g.place(r,c,N[n]); return g.grid[r][c]
def run(g,s): [g.tick() for _ in range(round(s*10))]
def ok(n,c): print('ok  ' if c else 'FAIL',n)
B=lambda r,x,n='buckethead',h=1290:Zombie(n,r,x,h)
where=lambda g,n:[c for c in range(9) if can(g,0,c,n)]

types=load_attributes('zombies'); levels=[random_level(np.random.default_rng(s),types) for s in range(2000)]; wet=[l for l in levels if 'water' in l]
ok(f'{len(wet)} of 2000 random levels have water',abs(len(wet)/2000-WATER_LEVELS)<.03)
ok('every tide line comes up, and no other',{l['water']['tide_line'] for l in wet}==set(range(TIDE_LINE[0],TIDE_LINE[1]+1)))
ok('the same rng gives the same level',all(random_level(np.random.default_rng(s),types)==levels[s] for s in range(50)))

tides=[l['water']['tides'] for l in wet]
ok('one tide for every wave, starting at the tide line',all(len(l['water']['tides'])==len(l['waves']) and l['water']['tides'][0]==l['water']['tide_line'] for l in wet))
ok('the tide is low (1), or from 3 columns up to the tide line',all(t==1 or 3<=t<=l['water']['tide_line'] for l in wet for t in l['water']['tides']))
steady=np.mean([len(set(t))==1 for t in tides]); changes=np.mean([a!=b for t in tides if len(set(t))>1 for a,b in zip(t,t[1:])]); low=np.mean([a==1 for t in tides if len(set(t))>1 for a in t])
ok(f'{steady:.0%} never move; the others change at {changes:.0%} of the waves (58% on day 30) and are low in {low:.0%} (30%)',.2<steady<.32 and .4<changes<.7 and .15<low<.4)

g=G(); ok('ordinary plants stay out of the water',where(g,'peashooter')==[0,1,2,3,4,5]); ok('plants that swim do not',where(g,'ghostpepper')==list(range(9)))
put(g,0,5,'peapod'); ok('a second Pea Pod only goes on a dry one',where(g,'peapod')==[0,1,2,3,4,5] and not can(g,0,6,'peapod'))
g=Game(5,9,np.random.default_rng(0)); g.choose(0); g.start(); ok('level_1 is dry',g.tide==g.tide_line==0 and not g.is_wet(8) and g.is_wet(9))
g=G(); lava,sap,gold=(g.cover(k,1,7,0,5) for k in ('lava','sap','gold')); dry=g.cover('lava',1,5,0,5); ok('water washes away lava and sap, but not gold',set(g.ground)=={('gold',1,7),('lava',1,5)})
z=B(0,6.5); g=G(z); p=put(g,0,5,'sapfling'); run(g,2); ok('so a Sap-fling does not slow zombies in the water',not z.slowed and not g.ground)
z=B(0,7.5,h=50); g=G(z); put(g,0,5,'sporeshroom'); run(g,2.5); ok('a Spore-shroom does not grow a new one in the water',not g.zombies and len(g.plants)==1)
z=B(0,4.5,h=50); g=G(z); put(g,0,3,'sporeshroom'); run(g,2.5); ok('but it does on dry sand',not g.zombies and len(g.plants)==2)
g=G(); g.ground['fallen',0,7]=g.cover('fallen',0,7,N['wallnut']); g.cover('fallen',0,5,N['wallnut']); g.cover('fallen',1,7,N['ghostpepper']); ok('Intensive Carrot: only brings back plants that can stand there',where(g,'intensivecarrot')==[5] and can(g,1,7,'intensivecarrot'))
put(g,1,7,'intensivecarrot'); ok('a swimming one comes back in the water',g.grid[1][7].type==N['ghostpepper'])
a,b=B(0,8),B(1,8); g=G(a); d=Game(5,9,np.random.default_rng(0)); run(g,5); ok('zombies walk through water at their normal speed',abs(8-a.x-5*types['buckethead']['speed'])<1e-9)
z=B(2,-.05); g=G(z,tides=(7,),line=7); far=B(2,7.5); g.zombies.append(far); run(g,3); ok('lawn mowers drive through water',not g.zombies)

# The tide: 3 columns first, 5 from the wave at 10 s on, and 1 from the wave at 20 s on
level={'starting_sun':50,'sky_sun_amount':50,'sky_sun_interval':10,'waves':[{'time':t,'flag':False} for t in (5,10,20)],'spawns':[{'time':9999,'zombie':'basic'}],'water':{'tide_line':6,'tides':[3,5,1]}}
def T():
    import simulation.game as module; module.random_level=lambda rng,types:level
    g=Game(5,9,np.random.default_rng(0),RANDOM_LEVEL); module.random_level=random_level; g.choose(0); g.start(); g.chosen=list(N.values()); return g
g=T(); put(g,0,3,'wallnut'); wall=put(g,0,4,'wallnut'); put(g,0,5,'sunflower'); swims=put(g,1,4,'ghostpepper'); g.cover('lava',2,4,0,60); g.cover('lava',2,3,0,60); g.cover('gold',2,4,0); g.cover('fallen',3,4,N['wallnut'])
run(g,9.9); a=len(g.plants),g.tide; g.tick(); ok(f'the tide comes in with the wave and takes the plants at once {a}',a==(4,3) and g.tide==5 and g.grid[0][4] is None and g.grid[0][5] is None)
ok('but not dry plants and plants that swim',g.grid[0][3] is not None and g.grid[1][4] is swims); ok('it washes away lava, and leaves gold',{k for k in g.ground}=={('lava',2,3),('gold',2,4),('fallen',3,4)})
ok('plants that the water took were not eaten',('fallen',0,4) not in g.ground); ok('nothing can be planted there',where(g,'peashooter')==[0,1,2])
run(g,9.9); a=g.tide; g.tick(); ok('it goes out with the next wave',a==5 and g.tide==1 and where(g,'peashooter')==[0,1,2,4,5,6,7] and g.grid[1][4] is swims); run(g,30); ok('and stays like that after the last wave',g.tide==1)

# Plays random games: the masks have to match what the game allows, for every plant on every tile
e=training_environemnt(level='random'); games=steps=0; seed=0
while games<12:
    seed+=1; o=e.reset(seed=seed)[0]; g=e.game
    if not g.tide_line: continue
    games+=1; r=np.random.default_rng(seed); wrong=0
    while True:
        m=e.action_masks()
        if steps%7==0 and g.status==PLAYING:
            seen=m[1:e.first_choose_action].reshape(5,9,-1)[:,:,1:]
            wrong+=any(seen[y,x,p]!=g.can_place(y,x,p) for y in range(5) for x in range(9) for p in range(len(N)))
            wrong+=o['water_grid'].sum()!=5*g.tide or o['tide_grid'].sum()!=5*g.tide_line or o['water_grid'][0,8]!=(g.tide>0)
            to_layers(o)
        o,_,t,u,_=e.step(int(r.choice(np.flatnonzero(m))) if not m[0] or r.random()<.3 else 0); steps+=1
        if not all(v.min()>=0 and v.max()<=1 for v in o.values()): wrong+=1
        if t or u: break
    if wrong: ok(f'the AI sees the right moves in game {seed}: {wrong} wrong',False)
ok(f'masks and observations match the game in {games} random games with water, {steps} steps',games==12)
