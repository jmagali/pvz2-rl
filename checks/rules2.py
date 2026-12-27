import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
N={n:i for i,n in enumerate(load_attributes('plants'))}
def G(*z,seed=0):
    g=Game(5,9,np.random.default_rng(seed)); g.choose(0); g.start(); g.chosen=list(N.values()); g.spawns=[{'time':9999,'zombie':'basic'}]; g.next_spawn=0; g.zombies=list(z); return g
def put(g,r,c,n): g.sun=9999; g.recharge=[0]*len(N); assert g.place(r,c,N[n]),n; return g.grid[r][c]
def run(g,s): [g.tick() for _ in range(round(s*10))]
def ok(n,c): print('ok  ' if c else 'FAIL',n)
B=lambda r,x,n='buckethead',h=1290:Zombie(n,r,x,h)
hits=butter=0
for s in range(60):
    z=B(0,5.0); g=G(z,seed=s); put(g,0,0,'kernelpult'); run(g,2.8); d=1290-z.health; hits+=d in(30,40); butter+=d==40
    if d==40: assert z.buttered and z.stunned
ok(f'kernel-pult deals 30 or 40, butter {butter}/60 (expected about 15)',hits==60 and 7<=butter<=24)
z=B(0,5.0); g=G(z); z.stunned,z.buttered=80,True; x=z.x; run(g,8); a=z.x; run(g,1); ok('butter holds for 8 s, then lets go',a==x and z.x<x and not z.stunned)
zs=[B(r,x) for r,x in ((1,3),(2,3),(3,4.9),(0,3),(2,5.3),(2,2.2),(2,1.3))]; g=G(*zs); put(g,2,2,'snapdragon'); g.tick(); d=[1290-z.health for z in zs]; ok(f'snapdragon: 3 rows, own cell and 2 ahead {d}',d==[30,30,30,0,0,30,0])
z=B(2,3); z.frozen=50; q=B(1,3); q.stunned,q.buttered=50,True; g=G(z,q); put(g,2,2,'snapdragon'); g.tick(); ok('fire melts ice but not butter',z.frozen==0 and q.stunned>0)
for n,dm in (('spikeweed',10),('spikerock',20)):
    a,b,c=B(0,4.3),B(0,4.5),B(1,4.3); g=G(a,b,c); p=put(g,0,4,n); run(g,1); ok(f'{n} hits everything on it twice a second, and is not eaten',1290-a.health==2*dm==1290-b.health and c.health==1290 and not a.eating and p.health==300)
a,b=B(0,4.95),B(0,4.99); g=G(a,b); p=put(g,0,4,'springbean'); g.tick(); ok('spring bean throws back only the first, 1.25 cells',abs(a.x-6.2)<.03 and b.x<5); run(g,1); ok('others eat it while it sleeps',p.health<300 and b.eating)
a=B(0,4.95); g=G(a); p=put(g,0,4,'springbean'); g.tick(); run(g,9.6); print('     with the zombie coming back, bean health left:',p.health); g=G(a); a.x=4.95; p=put(g,0,4,'springbean'); g.tick(); g.zombies=[B(3,8.9)]; run(g,9.8); s=p.timer; run(g,.3); ok('wakes up after 10 s',s>0 and p.timer==0 and g.grid[0][4] is p)
a=B(0,8.9); g=G(a); put(g,0,8,'springbean'); g.tick(); ok('not thrown off the lawn',a.x==9)
zs=[B(r,4) for r in range(5)]; g=G(*zs); put(g,2,1,'threepeater'); g.tick(); ok('threepeater shoots 3 rows',sorted(p.row for p in g.projectiles)==[1,2,3]); g=G(B(1,5)); put(g,0,1,'threepeater'); g.tick(); ok('2 rows at the edge, also for a zombie next door',sorted(p.row for p in g.projectiles)==[0,1])
zs=[B(1,3.5),B(3,5.9),B(2,6.2),B(0,4.5)]; g=G(*zs); put(g,2,4,'cherrybomb'); run(g,.9); early=len(g.zombies); g.tick(); ok('cherry bomb clears 3x3 after 1 s and is used up',early==4 and len(g.zombies)==2 and g.grid[2][4] is None and len(g.effects)==1); run(g,1); ok('blast disappears',not g.effects)
