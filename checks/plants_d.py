# The plants that cost gems
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.pieces import Zombie
N={n:i for i,n in enumerate(load_attributes('plants'))}
def G(*z,seed=0):
    g=Game(5,9,np.random.default_rng(seed)); g.choose(0); g.start(); g.chosen=list(N.values()); g.spawns=[{'time':9999,'zombie':'basic'}]; g.next_spawn=0; g.zombies=list(z); return g
def put(g,r,c,n): g.sun=9999; g.recharge=[0]*len(N); assert g.place(r,c,N[n]),n; return g.grid[r][c]
def run(g,s): [g.tick() for _ in range(round(s*10))]
def ok(n,c): print('ok  ' if c else 'FAIL',n)
B=lambda r,x,n='buckethead',h=1290:Zombie(n,r,x,h)
lost=lambda *zs,h=1290:[round(h-z.health,6) for z in zs]

a,b,c=B(2,5.5),B(2,6.5),B(1,5.5); g=G(a,b,c); p=put(g,2,4,'squash'); g.tick(); ok('squash jumps on the tile ahead for 1800, and is used up',lost(a,b,c)==[1800,0,0] and g.grid[2][4] is None and g.zombies==[b,c])
a,b,c=B(2,3.5),B(2,4.7),B(2,5.7); g=G(a,b,c); put(g,2,4,'squash'); g.tick(); ok('squash: the tile behind goes first',lost(a,b,c)==[1800,0,0])
a,b=B(2,4.2),B(2,4.9); g=G(a,b); put(g,2,4,'squash'); g.tick(); ok('squash hits everything on the tile',not g.zombies)
a=B(2,6.05); g=G(a); p=put(g,2,4,'squash'); g.tick(); ok('squash waits for zombies further away',a.health==1290 and g.grid[2][4] is p); run(g,.5); ok('squash jumps as soon as one is close',not g.zombies)
a,b=B(2,8.5),B(2,9.); g=G(a,b); put(g,2,8,'squash'); g.tick(); ok('squash in the last column works too',not g.zombies)

zs=[B(2,.2),B(2,4.5),B(2,8.9),B(1,4.5),B(3,4.5)]; zs[1].frozen=zs[1].chilled=50; g=G(*zs); put(g,2,4,'jalapeno'); run(g,.9); a=lost(*zs); g.tick(); ok(f'jalapeno burns its whole lane after 1 s, and is used up {lost(*zs)}',a==[0]*5 and lost(*zs)==[1800,1800,1800,0,0] and g.grid[2][4] is None and g.zombies==zs[3:])
z=B(2,8.5,h=5000); z.frozen=z.chilled=50; g=G(z); put(g,2,0,'jalapeno'); run(g,1); ok('jalapeno melts ice',not z.frozen and not z.chilled)
