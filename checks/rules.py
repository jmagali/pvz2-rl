import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
def G(*z,mow=True,lvl='level_1'):
    g=Game(5,9,np.random.default_rng(0),lvl); [g.choose(i) for i in range(7)]; g.start(); g.spawns=g.spawns[:1]+[{'time':9999,'zombie':'basic'}]; g.next_spawn=1; g.zombies=list(z); g.sun=9999
    if not mow: g.mowers=[None]*5
    return g
N={n:i for i,n in enumerate(load_attributes('plants'))}
def put(g,r,c,n):
    if N[n] not in g.chosen: g.chosen[0]=N[n]
    assert g.place(r,c,N[n]),n
def run(g,s): [g.tick() for _ in range(round(s*10))]
def ok(name,c): print('ok  ' if c else 'FAIL',name)
g=Game(5,9,np.random.default_rng(0)); g.tick(); ok('no time passes while choosing',g.ticks==0 and not g.place(0,0,0) and not g.start())
[g.choose(i) for i in range(8)]; ok('only 7 plants fit',g.chosen==list(range(7))); g.choose(3); ok('can put one back',3 not in g.chosen); g.start(); ok('plants left behind cannot be placed',not g.is_ready(3) and not g.choose(3))
z=Zombie('buckethead',0,8.9,1290); g=G(z); put(g,0,0,'repeater'); run(g,1.4); n=len(g.projectiles); ok('repeater fires 2 peas',n==2)
zs=[Zombie('buckethead',0,x,1290) for x in (5,5.8,6.6,7.4)]; g=G(*zs); put(g,0,2,'bloomerang'); run(g,2.8); ok('bloomerang hits 3 zombies twice, not the 4th: '+str([1290-z.health for z in zs]),[1290-z.health for z in zs]==[40,40,40,0] or [1290-z.health for z in zs]==[40,40,40,0][::1])
for x,hit in ((3.9,True),(5.9,True),(6.2,False),(2.6,True),(2.3,False)):
    z=Zombie('buckethead',0,x,1290); g=G(z); put(g,0,4,'bonkchoy'); g.tick(); ok(f'bonk choy at 4 vs zombie at {x}: {"hit" if hit else "out of reach"}',(z.health<1290)==hit)
z=Zombie('buckethead',0,4.5,1290); g=G(z); put(g,0,4,'bonkchoy'); run(g,2); ok('5 punches in 2 seconds',1290-z.health==75)
a,b=Zombie('basic',0,4.5,190),Zombie('basic',0,4.6,190); g=G(a,b); put(g,0,4,'iceberglettuce'); run(g,1); x=a.x; run(g,8.5); ok('iceberg freezes only the first, and is used up',a.x==x and b.x<4 and g.grid[0][4] is None); run(g,2); ok('thaws after 10 seconds',a.x<x)
g=G(); s=g.sun; put(g,0,0,'twinsunflower'); s=g.sun; run(g,34); ok('twin sunflower makes 100 after 34 s',g.sun-s==100+3*50)
A=[Zombie('buckethead',2,x,1290) for x in (.05,3,8)]; o=Zombie('basic',1,5,190); g=G(*A,o); run(g,.3); ok('mower starts when a zombie passes the edge',g.status==PLAYING); run(g,3); ok('mower clears only its row and is gone',g.zombies==[o] and g.mowers[2] is None and sum(m is not None for m in g.mowers)==4)
g.zombies.append(Zombie('basic',2,.05,190)); run(g,1); ok('next zombie in that row loses the level',g.status==LOST and not g.release_mower(1))
f=Zombie('basic',3,8.5,190); g=G(f); ok('released by hand, once',g.release_mower(3) and not g.release_mower(3)); run(g,3); ok('clears the row early',f not in g.zombies)
