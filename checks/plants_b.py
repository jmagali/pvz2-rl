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

stats('puffshroom',0,5,150)
z=B(0,6.05); g=new(z); p=put(g,0,2,'puffshroom'); run(g,1); a=len(g.projectiles); z.x=5.9; run(g,1.4*5-.1); b=len(g.projectiles)+(1290-z.health)/20; ok(f'puff-shroom: reaches 3 tiles, and shoots every 1.4 s ({b:.0f} shots in 7 s)',a==0 and b==5)
run(g,2.5); ok(f'20 damage a shot {lost(z)}',z.health<1290 and lost(z)[0]%20==0)
z=B(0,6.2); g=new(z); p=put(g,0,2,'puffshroom'); g._sort_zombies(); g.shoot(p,0,2.5); run(g,3); ok('its spores end after 3 tiles',not g.projectiles and z.health==1290)
g=new(); p=put(g,0,2,'puffshroom'); run(g,59.9); a=g.grid[0][2]; g.tick(); ok('it is gone after 60 s',a is p and g.grid[0][2] is None)

stats('fumeshroom',125,5,300)
zs=[B(0,x) for x in (1.3,1.5,3,4,6.9,7.1)]+[B(1,4)]; g=new(*zs); put(g,0,2,'fumeshroom'); g.tick(); a=lost(*zs); ok(f'fume-shroom: 40 to its own tile and 4 ahead, only its own lane {a}',a==[0,40,40,40,40,0,0])
run(g,2.3); a=lost(*zs)[2]; g.tick(); ok('every 2.4 s',a==40 and lost(*zs)[2]==80)

z=B(1,4); g=new(z); g.fill_with_sun(z,.2,300); s=g.sun; g.damage(z,20); a=g.sun-s; g.damage(z,20); b=g.sun-s; g.damage(z,60); ok(f'zombies can drop sun for damage, in steps of 5 {a,b,g.sun-s}',(a,b,g.sun-s)==(0,5,20))
g.fill_with_sun(z,.2,300); z.health=9999; [g.damage(z,20) for _ in range(200)]; ok('at most 300, also when it is filled again',g.sun-s==300)
z=B(1,4,'basic',50); g=new(z); g.fill_with_sun(z,.2,300); s=g.sun; g.damage(z,1800); g.damage(z,1800); ok('damage beyond its health gives nothing',g.sun-s==10)
z=B(1,4); g=new(z); g.auto_collect=False; g.fill_with_sun(z,.2,300); s=g.sun; g.damage(z,150); ok('for a person it lies on the lawn',g.sun==s and [q.amount for q in g.suns]==[30] and near(g.suns[0].start[0],4.3))

stats('sunbean',50,20,50)
z,q=B(1,4.5,still=False),B(1,6); g=new(z,q); p=put(g,1,4,'sunbean'); s=g.sun; run(g,.4); a=g.grid[1][4]; g.tick(); ok('sun bean: eaten after 0.5 s',a is p and g.grid[1][4] is None and g.sun==s)
g.damage(z,100); g.damage(q,100); ok(f'then that zombie drops 20 sun for 100 damage, others nothing ({g.sun-s})',g.sun-s==20); g.damage(z,5000); ok(f'and for its {z.health+5000:.0f} health that were left, {g.sun-s} sun in all',g.sun-s==255)
