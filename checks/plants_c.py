# The plants from Neon Mixtape Tour, Jurassic Marsh and Modern Day
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.pieces import Zombie
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def new(*zombies,seed=0):
    g=Game(5,9,np.random.default_rng(seed)); g.choose(0); g.start(); g.chosen=list(range(len(g.plant_names)))
    g.spawns=[{'time':9999,'zombie':'basic'}]; g.next_spawn=0; g.zombies=list(zombies); return g
def number(g,name): return g.plant_names.index(name)
def ready(g): g.sun=9999; g.recharge=[0]*len(g.plant_names)
def put(g,row,col,name): ready(g); assert g.place(row,col,number(g,name)),name; return g.grid[row][col]
def run(g,seconds): [g.tick() for _ in range(round(seconds*10))]
B=lambda row,x,name='buckethead',health=1290: Zombie(name,row,x,health)
lost=lambda *zombies: [round(1290-z.health) for z in zombies]

zs=[B(1,3),B(2,4.5),B(3,5.9),B(2,6.2),B(0,4),B(2,2.2)]; g=new(*zs); p=put(g,2,4,'phatbeet'); [setattr(z,'stunned',9999) for z in zs]
g.tick(); ok(f'phat beet: 15 in 3x3 {lost(*zs)}',lost(*zs)==[15,15,15,0,0,0]); run(g,3.9); a=lost(*zs)[0]; g.tick(); ok(f'the fifth beat does 45: {a} and then {lost(*zs)[0]}',a==60 and lost(*zs)[0]==105); run(g,5); ok('the same again 5 s later',lost(*zs)[0]==210)
g=new(B(2,8.5)); p=put(g,2,4,'phatbeet'); run(g,2); ok('waits while nobody is near',p.count==1 and p.timer==0)
