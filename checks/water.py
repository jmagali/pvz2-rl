# Levels with water
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.environment import training_environemnt
from simulation.levels import TIDE_LINE,random_level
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
ok(f'{len(wet)} of 2000 random levels have water, all in Big Wave Beach',{l['world'] for l in wet}=={'big_wave_beach'} and abs(len(wet)/2000-1/11)<.03)
ok('every tide line comes up, and no other',{l['water']['tide_line'] for l in wet}==set(range(TIDE_LINE[0],TIDE_LINE[1]+1)))
ok('the same rng gives the same level',all(random_level(np.random.default_rng(s),types)==levels[s] for s in range(50)))

wet+=[random_level(np.random.default_rng(s),types,world='big_wave_beach') for s in range(3000,3500)]
tides=[l['water']['tides'] for l in wet]
ok('one tide for every wave, starting at the tide line',all(len(l['water']['tides'])==len(l['waves']) and l['water']['tides'][0]==l['water']['tide_line'] for l in wet))
ok('the tide is low (1), or from 3 columns up to the tide line',all(t==1 or 3<=t<=l['water']['tide_line'] for l in wet for t in l['water']['tides']))
# The ambushes at low tide add to this
tides=[l['water']['tides'] for l in wet if 'low_tide' not in l]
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
    import simulation.game as module; module.random_level=lambda *_:level
    g=Game(5,9,np.random.default_rng(0),RANDOM_LEVEL); module.random_level=random_level; g.choose(0); g.start(); g.chosen=list(N.values()); return g
g=T(); put(g,0,3,'wallnut'); wall=put(g,0,4,'wallnut'); put(g,0,5,'sunflower'); swims=put(g,1,4,'ghostpepper'); g.cover('lava',2,4,0,60); g.cover('lava',2,3,0,60); g.cover('gold',2,4,0); g.cover('fallen',3,4,N['wallnut'])
run(g,9.9); a=len(g.plants),g.tide; g.tick(); ok(f'the tide comes in with the wave and takes the plants at once {a}',a==(4,3) and g.tide==5 and g.grid[0][4] is None and g.grid[0][5] is None)
ok('but not dry plants and plants that swim',g.grid[0][3] is not None and g.grid[1][4] is swims); ok('it washes away lava, and leaves gold',{k for k in g.ground}=={('lava',2,3),('gold',2,4),('fallen',3,4)})
ok('plants that the water took were not eaten',('fallen',0,4) not in g.ground); ok('nothing can be planted there',where(g,'peashooter')==[0,1,2])
run(g,9.9); a=g.tide; g.tick(); ok('it goes out with the next wave',a==5 and g.tide==1 and where(g,'peashooter')==[0,1,2,4,5,6,7] and g.grid[1][4] is swims); run(g,30); ok('and stays like that after the last wave',g.tide==1)

# Lily Pad
g=G(tides=(3,),line=5); ok('Lily Pads go on water and on the sand it can reach',where(g,'lilypad')==[4,5,6,7,8] and g.plant_types[N['lilypad']]['sun_cost']==25)
g.sun=9999; g.place(0,7,N['lilypad']); pad=g.pads[0][7]; ok('it is below the other plants',g.grid[0][7] is None and g.lily_pads==[pad] and not can(g,0,7,'lilypad'))
no=[n for n in N if not can(g,0,7,n)]; ok(f'only these can not stand on it: {no}',set(no)=={n for n in ('gravebuster','hotpotato','potatomine','celerystalker','primalpotatomine','tanglekelp','lilypad','intensivecarrot','perfumeshroom') if n in N})
ok('mines go on wet sand',can(g,0,4,'potatomine') and not can(g,0,8,'potatomine'))
put(g,0,7,'peapod'); put(g,0,7,'peapod'); ok('Pea Pod grows on it',g.grid[0][7].count==2)
ok('the shovel takes the plant first, then the pad',g.remove(0,7) and g.grid[0][7] is None and g.pads[0][7] is pad and g.remove(0,7) and g.pads[0][7] is None and not g.remove(0,7))
z=B(0,7.5); g=G(z); g.sun=9999; g.place(0,7,N['lilypad']); nut=put(g,0,7,'sunflower'); pad=g.pads[0][7]; run(g,2); a=300-nut.health; ok(f'zombies eat the plant on it, and not the pad: {a:.0f} damage in 2 s',a==200 and pad.health==300 and z.eating)
run(g,1); a=pad.health; run(g,2.9); b=pad.health; run(g,.2); ok(f'then the pad stays, and is eaten after that: {a:.0f}, {b:.0f} health left',g.grid[0][7] is None and a>=290 and 0<b<=20 and g.pads[0][7] is None); x=z.x; run(g,1); ok('and the zombie walks on',z.x<x)
g=G(); g.chosen=[N['intensivecarrot']]; g.sun=9999; g.put(0,7,N['lilypad']); nut=g.put(0,7,N['wallnut']); g._bite(B(0,7.5),nut,9999); ok('Intensive Carrot brings back the plant on it',g.grid[0][7] is None and can(g,0,7,'intensivecarrot') and g.place(0,7,N['intensivecarrot']) and g.grid[0][7].type==N['wallnut'] and g.pads[0][7] is not None)
z=B(0,4.5); g=G(z); g.sun=9999; g.place(0,4,N['lilypad']); run(g,2); ok('zombies walk over one on dry sand',not z.eating and g.pads[0][4].health==300 and z.x<4.5)
g=T(); g.sun=9999; g.place(0,4,N['lilypad']); p=put(g,0,4,'peashooter'); run(g,20.5); ok('a plant on a pad stays when the water comes and goes',g.grid[0][4] is p and g.pads[0][4] is not None)
z=B(0,7.5); g=G(z); g.sun=9999; g.put(0,7,N['lilypad']); put(g,0,7,'lavaguava'); g.tick(); ok('Lava Guava on a pad: 200 damage, no lava, and the pad stays',z.health==1090 and not g.ground and g.grid[0][7] is None and g.pads[0][7] is not None)
g=G(); g.put(0,7,N['lilypad']); put(g,0,7,'goldleaf'); g.sun=0; run(g,1); a=g.sun; g.sun=125; g.recharge=[0]*len(N); g.place(0,7,N['guacodile']); run(g,.1); ok('Gold Leaf works on a pad: 50 sun for the next plant on it, and none for the pad',a==0 and g.has_patch('gold',0,7) and g.sun==50)
z=B(0,7.5,h=50); g=G(z); g.sun=9999; g.put(0,7,N['lilypad']); g.shoot(g.put(0,5,N['sporeshroom']),0,5.5); g.plants[0].timer=999; run(g,2); ok('Spore-shroom grows on an empty pad',not g.zombies and g.grid[0][7] is not None)
g=Game(5,9,np.random.default_rng(0)); ok('nobody can bring it to a level without water',not g.choose(N['lilypad']))

# Tangle Kelp
g=G(); ok('Tangle Kelp only goes in water',where(g,'tanglekelp')==[6,7,8]); g.put(0,7,N['lilypad']); ok('and not on a Lily Pad',where(g,'tanglekelp')==[6,8])
a,b,c=B(0,8.1),B(0,8.1),B(1,7.9); a.weakness=2; g=G(a,b,c); p=put(g,0,7,'tanglekelp'); run(g,.5); ok('it waits until a zombie reaches it',len(g.zombies)==3 and g.grid[0][7] is p and p.health==300)
run(g,.2); ok('kills only the first one, whatever its health, and is used up',g.zombies==[b,c] and b.health==1290 and g.grid[0][7] is None and not a.eating); x=b.x; run(g,1); ok('the next one walks on',abs(x-b.x-types['buckethead']['speed'])<1e-9)
g=T(); p=put(g,0,7,'tanglekelp'); q=put(g,0,8,'tanglekelp'); run(g,19.9); a=len(g.plants); g.tick(); ok('it disappears when the water leaves its tile',a==2 and g.plants==[q])
ok('it costs 25 and recharges in 20 s',[g.plant_types[N['tanglekelp']][k] for k in ('sun_cost','seed_recharge_time')]==[25,20])

# Guacodile
def shots(g,s): seen=set(); [(g.tick(),seen.update(g.projectiles)) for _ in range(round(s*10))]; return len(seen)
def guac(col,pad=False,x=8.5): z=B(0,x,h=9999); g=G(z); pad and g.put(0,7,N['lilypad']); return g,z,put(g,0,col,'guacodile')
a,b,c=[shots(guac(*q)[0],3.7) for q in ((5,),(6,),(7,True))]; ok(f'Guacodile shoots every 1.8 s on land and on a Lily Pad, but not in water {a,b,c}',(a,b,c)==(3,0,3))
g=T(); p=put(g,0,4,'guacodile'); z=B(0,8.9,h=9999); z.stunned=999; g.zombies=[z]; a=shots(g,9.9); g.projectiles=[]; b=shots(g,10); c=shots(g,3.7); ok(f'it stops when the water comes in, and goes on when it is gone {a,b,c}',a==6 and b==0 and c==3 and g.grid[0][4] is p)
a,b,c=B(0,7.9),B(0,8.5),B(1,7.9); g=G(a,b,c); put(g,0,7,'guacodile'); run(g,2); ok(f'its rush for 150 also works in water {[1290-z.health for z in (a,b,c)]}',[1290-z.health for z in (a,b,c)]==[150,150,0] and g.grid[0][7] is None and not g.projectiles)

# Plays random games: the masks have to match what the game allows, for every plant on every tile
e=training_environemnt(level='random'); games=steps=both=0; seed=0
while games<12:
    seed+=1; o=e.reset(seed=seed)[0]; g=e.game
    if not g.tide_line: continue
    games+=1; r=np.random.default_rng(seed); wrong=0
    for n in ('lilypad','tanglekelp','sunflower'):
        if n in N: o=e.step(e.first_choose_action+N[n])[0]
    while True:
        m=e.action_masks()
        if steps%7==0 and g.status==PLAYING:
            seen=m[1:e.first_choose_action].reshape(5,9,-1)[:,:,1:]
            wrong+=any(seen[y,x,p]!=g.can_place(y,x,p) for y in range(5) for x in range(9) for p in range(len(N)))
            wrong+=o['water_grid'].sum()!=5*g.tide or o['tide_grid'].sum()!=5*g.tide_line or o['water_grid'][0,8]!=(g.tide>0)
            wrong+=any((o['plant_position_grid'][y,x,N['lilypad']]>0)!=(g.pads[y][x] is not None) or bool(o['plant_position_grid'][y,x].sum()-1>0)!=bool(g.grid[y][x] and g.pads[y][x]) for y in range(5) for x in range(9))
            both+=sum(bool(g.pads[p.row][p.col]) for p in g.plants); to_layers(o)
        o,_,t,u,_=e.step(int(r.choice(np.flatnonzero(m))) if not m[0] or r.random()<.3 else 0); steps+=1
        if not all(v.min()>=0 and v.max()<=1 for v in o.values()): wrong+=1
        if t or u: break
    if wrong: ok(f'the AI sees the right moves in game {seed}: {wrong} wrong',False)
ok(f'masks and observations match the game in {games} random games with water, {steps} steps',games==12)
ok(f'plants stood on pads {both} times',both>20)
