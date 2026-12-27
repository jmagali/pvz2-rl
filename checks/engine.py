# The shared mechanics in game.py, tried out by changing the stats of existing plants
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.game import *
from simulation.pieces import Zombie
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def new(*zombies,seed=0):
    g=Game(5,9,np.random.default_rng(seed)); g.choose(0); g.start(); g.chosen=list(range(len(g.plant_names)))
    g.spawns=[{'time':9999,'zombie':'basic'}]; g.next_spawn=0; g.zombies=list(zombies); return g
def put(g,row,col,name,**stats):
    i=g.plant_names.index(name); g.plant_types[i].update(stats); g.sun=9999; g.recharge=[0]*len(g.plant_names); assert g.place(row,col,i); return g.grid[row][col]
def run(g,seconds): [g.tick() for _ in range(round(seconds*10))]
B=lambda row,x,name='buckethead',health=1290: Zombie(name,row,x,health)
near=lambda a,b: abs(a-b)<1e-6
speed=load_attributes('zombies')['basic']['speed']

z=B(0,8); g=new(z); run(g,1); full=8-z.x; g.chill(z,2); a=z.x; run(g,2); half=a-z.x; run(g,1); ok('chill halves the speed for 2 s, then it ends',near(full,speed) and near(half,speed) and near(a-half-z.x,speed))
z=B(0,8); g=new(z); g.chill(z,5); g.damage(z,1,thaws=True); ok('fire ends a chill',z.chilled==0); g.slow(z,5); g.damage(z,1,thaws=True); ok('but not other slowness',z.slowed==50)
z=B(0,4.5); g=new(z); p=put(g,0,4,'wallnut'); run(g,1); a=4000-p.health; g.slow(z,1); run(g,1); ok(f'slow zombies eat half as fast: {a:.0f} and {4000-p.health-a:.0f} a second',near((4000-p.health-a)*2,a))
z=B(0,8,'basic',190); g=new(z); g.poison(z,30,30); run(g,3); a=z.health; run(g,3.4); ok('poison does 30 a second and kills',near(a,100) and not g.zombies)
z=B(0,8); z.weakness=2; g=new(z); g.damage(z,100); ok('weak zombies take double damage',z.health==1090)
z=B(0,8); g=new(z); g.stun(z,2); a=z.x; run(g,2); b=z.x; run(g,1); ok('a stun holds for 2 s',a==b and z.x<b)
a,b=B(1,4,'basic',190),B(1,6); g=new(a,b); g.charm(a); g.tick(); ok('a charmed zombie changes sides and does not count for winning',g.zombies==[b] and g.allies==[a]); x=a.x; run(g,2); ok('it walks to the right',a.x>x); run(g,8); ok(f'they fight: {190-a.health:.0f} and {1290-b.health:.0f} damage',a.health<190 and b.health<1290 and (near(190-a.health,1290-b.health) or not g.allies))
g=new(B(1,8.9,'basic',190)); g.charm(g.zombies[0]); g.next_spawn=1; g.tick(); ok('the level is won when only allies are left',g.status==WON)
z=B(2,1); g=new(z); p=put(g,2,4,'peashooter'); g._sort_zombies(); g.shoot(p,2,4.5,direction=-1); run(g,2.5); ok('shots to the left hit too',z.health==1270)
g=new(B(2,1)); p=put(g,2,4,'peashooter'); g._sort_zombies(); s=g.shoot(p,1,4.5,direction=-1)[0]; run(g,4); ok('and leave at the left edge',s not in g.projectiles)
z=B(3,6.2); g=new(z); p=put(g,1,4,'peashooter'); g._sort_zombies(); s=g.shoot(p,1,4.5)[0]; s.rise=s.speed; run(g,1.4); ok('diagonal shots change rows',z.health==1270)
z=B(0,8); g=new(z); put(g,0,2,'peashooter',reach=3); run(g,1); a=len(g.projectiles); z.x=5.9; run(g,.1); ok('a short reach waits until the zombie is close',a==0 and len(g.projectiles)==1); z.x=8; s=g.projectiles[0]; run(g,3); ok('and the shot ends after 3 tiles',s not in g.projectiles and z.health==1290)
z=B(0,4.9); g=new(z); p=put(g,0,4,'wallnut',arm_time=3); ok('a mine is asleep first',g.is_asleep(p)); run(g,1); ok('and can be eaten then',p.health<4000); run(g,2.1); ok('awake after its time',not g.is_asleep(p))
g=new(); p=put(g,0,0,'wallnut',life_time=5); run(g,4.9); a=g.grid[0][0]; run(g,.2); ok('a plant with a life time disappears',a is p and g.grid[0][0] is None)
g=new(); g.auto_collect=False; s=g.sun; g.make_sun(75,1,1); g.make_sun(25,1,1); ok('suns for a person add up',[q.amount for q in g.suns]==[50,25,25]); g.auto_collect=True; g.make_sun(75,1,1); ok('and for the AI',g.sun==s+75)
z=B(1,3); g=new(z); g.tick(); g.move_row(z,2); ok('moving to another row',z.row==2 and z in g.in_row[2] and z not in g.in_row[1]); g.push_back(z,20); ok('pushed back, but not off the lawn',z.x==9)
g=new(); p=g.cover('lava',2,3,0,seconds=2,blocks=True); a=g.is_free(2,3); run(g,2); ok('lava blocks its tile until it is gone',not a and g.is_free(2,3) and not g.ground); g.cover('gold',1,1,0); run(g,60); ok('gold stays, and plants can go on it',g.has_patch('gold',1,1) and g.is_free(1,1))
g=new(); g.status=CHOOSING; g.chosen=[]; g.plant_types[2]['needs']='water'; a=g.choose(2); g.level={**g.level,'water':{}}; ok('plants that need water stay home without it',not a and g.choose(2))
