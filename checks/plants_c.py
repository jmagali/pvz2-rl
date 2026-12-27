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

z=B(1,4.9); g=new(z); p=put(g,1,4,'celerystalker'); run(g,1.9); a=(z.health,p.count,p.health); ok('celery stalker is hidden, and zombies walk over it',a==(1290,0,1200) and z.x<4.6 and g.look(p)==1)
z.x,z.stunned=4.5,9999; run(g,1); ok('leaves a zombie alone that is still in front of it',z.health==1290 and p.count==0)
z.x=3.9; g.tick(); ok('hits a zombie that has passed it',z.health==1190 and g.look(p)==0); run(g,1); ok('100 every 0.5 s',z.health==990)
b=B(1,4.8); g.zombies.append(b); run(g,1); ok(f'zombies from the right can eat it while it is up: {1200-p.health:.0f}',b.eating and abs(p.health-1100)<1e-6 and b.health==1290)
g.zombies=[B(3,8)]; run(g,2.9); a=p.count; run(g,.6); ok('hides again after 3 s',a>0 and p.count==0)
zs=[B(1,x) for x in (3.0,2.9,3.89,3.95,4.6,5.2)]+[B(0,3.5)]; [setattr(z,'stunned',9999) for z in zs]; g=new(*zs); put(g,1,4,'celerystalker'); g.tick(); ok(f'reaches the tile to its left, and nothing in front of it {lost(*zs)}',lost(*zs)==[100,0,100,0,0,0,0])

zs=[B(0,2,'basic',40),B(1,5,'conehead',100),B(2,3,'buckethead',700),B(4,8.5,'buckethead',1290)]; g=new(*zs); ready(g); g.place(2,4,number(g,'thymewarp'))
ok(f'thyme warp sends all zombies back and heals only their bodies {[z.health for z in zs]}',[z.health for z in zs]==[190,190,700,1290] and all(z.x==9 for z in zs)); ok('and is used up',g.grid[2][4] is None and g.recharge[number(g,'thymewarp')]==900)

rows=[]
for s in range(40):
    zs=[B(2,4.9),B(2,4.8),B(2,4.7)]; g=new(*zs,seed=s); p=put(g,2,4,'garlic'); g.tick(); rows+=[z.row for z in zs]
    if s==0: a=[z.x for z in zs]; ok('garlic: every zombie bites once, is stunned and changes lanes',p.health==570 and all(z.row!=2 and z.stunned==10 and not z.eating for z in zs) and all(z in g.in_row[z.row] for z in zs) and len(g.zombies)==3); run(g,1); b=[z.x for z in zs]; g.tick(); ok('for 1 s',a==b and all(z.x<x for z,x in zip(zs,b)))
ok(f'both lanes are as likely: {rows.count(1)} up, {rows.count(3)} down',set(rows)=={1,3} and 35<rows.count(1)<85)
z=B(0,4.9); g=new(z); put(g,0,4,'garlic'); g.tick(); ok('from the top lane there is only one way',z.row==1)

z,q=B(1,5),B(1,5.2); g=new(z,q); z.stunned=q.stunned=9999; p=put(g,1,2,'sporeshroom'); run(g,2.8); ok('spore-shroom: 50 to the first zombie',lost(z,q)==[50,0] and g.projectiles==[]); run(g,2.9); ok('every 2.9 s',lost(z,q)==[100,0])
z=B(1,5.4,'basic',50); g=new(z,B(3,8)); z.stunned=99; p=put(g,1,2,'sporeshroom'); sun=g.sun; run(g,2); q=g.grid[1][5]; ok('a new one grows where a zombie died, for free',q is not None and q.type==p.type and z not in g.zombies and g.sun==sun)
z=B(1,5.4,'basic',50); g=new(z,B(3,8)); z.stunned=99; put(g,1,2,'sporeshroom'); w=put(g,1,5,'wallnut'); run(g,2); ok('but not on top of another plant',g.grid[1][5] is w and z not in g.zombies)
z=B(1,5.4,'basic',50); g=new(z,B(3,8)); z.stunned=99; put(g,1,2,'peashooter'); run(g,6); ok('and not where other plants killed a zombie',z not in g.zombies and g.grid[1][5] is None)

z=B(1,4.9); g=new(z); p=put(g,1,4,'peashooter'); c=number(g,'intensivecarrot'); ready(g); ok('intensive carrot only goes where a plant was eaten',not any(map(any,g.tiles_for(c))))
run(g,3.2); a=[(r,k) for r,row in enumerate(g.tiles_for(c)) for k,free in enumerate(row) if free]; ok(f'and that is {a}',a==[(1,4)] and g.has_patch('fallen',1,4)); z.x=8; ready(g); g.place(1,4,c); q=g.grid[1][4]; ok('brings the plant back with half its health',q.type==p.type and q is not p and q.health==150 and not g.ground)
def eaten(name,brought=True):
    g=new(B(1,4.9)); g.chosen=[number(g,name)]+[number(g,'intensivecarrot')]*brought; p=put(g,1,4,name); p.health=5; g.tick(); assert g.grid[1][4] is None; g.zombies[0].x=8; return g
g=eaten('wallnut',False); ok('nothing is remembered without the carrot',not g.ground)
g=eaten('wallnut'); g.chosen.append(number(g,'peashooter')); put(g,1,4,'peashooter'); a=dict(g.ground); g.remove(1,4); ok('not after something else was planted',not a and not g.fits(1,4,c))
g=eaten('wallnut'); g.put(1,4,0); ok('or grew there',not g.ground)
g=new(); g.chosen=[0,c]; put(g,1,4,'peashooter'); g.remove(1,4); ok('and not for plants that were dug up',not g.ground)

stunned=pushed=0
for s in range(100):
    z=B(0,3); z.slowed=99; g=new(z,seed=s); put(g,0,2,'primalpeashooter'); x=z.x
    while z.health==1290: x=z.x; g.tick()
    pushed+=z.x>x+.9 and not z.stunned; stunned+=abs(z.x-x)<.03 and z.stunned==4; assert z.health==1240
ok(f'primal peashooter: 50 damage, {stunned} stunned for 0.5 s and {pushed} pushed back 1 tile',stunned+pushed==100 and 35<pushed<65)
z=B(0,3.5); g=new(z); put(g,0,2,'primalpeashooter'); g.tick(); run(g,2.8); a=len(g.projectiles); run(g,.1); ok('shoots every 2.9 s',a==0 and len(g.projectiles)==1)

z=B(0,4.9); g=new(z); p=put(g,0,4,'primalwallnut'); run(g,30); a=p.health; run(g,10.2); ok('primal wall-nut holds one zombie for 40 s',abs(a-1000)<1e-3 and g.grid[0][4] is None and g.recharge[p.type]==0); g=new(); g.sun=75; ok('and costs 75',g.place(0,0,number(g,'primalwallnut')) and g.sun==0 and g.recharge[number(g,'primalwallnut')]==50)

kicked=[]
for s in range(60):
    zs=[B(1,x) for x in (2,3,4,5,6,7,8)]+[B(0,3)]; g=new(*zs,seed=s); [setattr(z,'stunned',999) for z in zs]; ready(g); g.place(1,6,number(g,'perfumeshroom')); a=g.grid[1][6]; run(g,4); kicked.append(8-len(g.zombies)); assert g.zombies==zs[kicked[-1]:] and a is None and not g.projectiles
ok(f'perfume-shroom: the first 1 to 5 zombies in the row are gone {[kicked.count(i) for i in range(1,6)]}',set(kicked)=={1,2,3,4,5})
g=new(B(3,5)); ready(g); g.place(1,0,number(g,'perfumeshroom')); run(g,3.4); a=len(g.projectiles); run(g,.4); ok('the runner leaves when the row is empty',a==1 and not g.projectiles and len(g.zombies)==1)
g=new(B(1,5)); g.next_spawn=1; ready(g); g.place(1,0,number(g,'perfumeshroom')); run(g,3); ok('kicked zombies count as defeated',g.status==WON)

g=new(B(4,8.9)); g.zombies[0].stunned=9999; g.level={**g.level,'sky_sun_amount':0}; p=put(g,0,0,'primalsunflower'); s=g.sun; run(g,33.9); a=g.sun-s; g.tick(); b=g.sun-s; run(g,34); ok(f'primal sunflower: 75 sun every 34 s ({a}, {b}, {g.sun-s})',(a,b,g.sun-s)==(0,75,150))
g.auto_collect=False; run(g,34); ok('in full for a person too',sum(s.amount for s in g.suns if s.amount)==75)

z=B(1,4.95); g=new(z); p=put(g,1,4,'primalpotatomine'); run(g,2); ok('primal potato mine can be eaten before it is armed',z.eating and p.health==100 and z.health==1290 and g.look(p)==1)
zs=[B(1,4.4),B(0,3.1),B(2,5.9),B(1,6.2),B(3,4)]; [setattr(z,'stunned',52) for z in zs]; g=new(*zs); p=put(g,1,4,'primalpotatomine'); run(g,5.2); a=len(g.zombies); g.tick(); ok('explodes 5 s after planting: everything in 3x3, and is used up',a==5 and g.zombies==[zs[3],zs[4]] and g.grid[1][4] is None)
z=B(1,4.95,'buckethead',3000); g=new(z); p=put(g,1,4,'primalpotatomine'); p.timer=0; g.tick(); ok('for 2400',z.health==600)

def moon(*places):
    g=new(B(4,8.9)); g.zombies[0].stunned=9999; g.level={**g.level,'sky_sun_amount':0}; p=put(g,1,1,'moonflower'); [put(g,r,c,n) for r,c,n in places]; s=g.sun; run(g,33.9); a=g.sun-s; g.tick(); return a,g.sun_from(p)
ok('moonflower alone: 25 sun',moon()==(0,25)); a=[moon(*[(0,c,'moonflower') for c in range(n)])[1] for n in (1,2,3)]+[moon(*[(0,c,'moonflower') for c in range(3)],(2,2,'moonflower'))[1]]; ok(f'25 more for each shadow plant around it, at most 100 {a}',a==[50,75,100,100])
ok('other plants and plants further away do not count',moon((0,0,'peashooter'),(1,3,'moonflower'))[1]==25)
g=new(B(4,8.9)); g.zombies[0].stunned=9999; g.level={**g.level,'sky_sun_amount':0}; put(g,1,1,'moonflower'); s=g.sun; run(g,34); ok('every 34 s',g.sun-s==25)

zs=[B(1,4.5),B(1,5.9),B(1,6.1),B(0,4.5)]; [setattr(z,'stunned',9999) for z in zs]; g=new(*zs); p=put(g,1,4,'nightshade'); g.tick(); ok(f'nightshade: 200 to those right in front {lost(*zs)}',lost(*zs)==[200,200,0,0] and p.count==2)
run(g,3.9); a=lost(*zs)[0]; g.tick(); b=lost(*zs)[0]; run(g,30); ok(f'three times, every 4 s ({a}, {b}, {lost(*zs)[0]})',(a,b,lost(*zs)[0],p.count,g.look(p))==(200,400,600,0,3) and not g.projectiles)
z=B(1,8.5); z.stunned=9999; g=new(z); p=put(g,1,4,'nightshade'); run(g,2); a=p.count; put(g,2,3,'moonflower'); run(g,3.5); ok('with power it throws leaves for 100',a==3 and lost(z)==[100] and p.count==2)
g=new(B(3,8)); g.zombies[0].stunned=9999; p=put(g,1,4,'nightshade'); p.count=0; run(g,10); a=p.count; put(g,2,3,'moonflower'); run(g,4.9); b=p.count; run(g,.2); c=p.count; run(g,30); ok(f'and one leaf grows back every 5 s ({a}, {b}, {c}, {p.count})',(a,b,c,p.count)==(0,0,1,3))

z,q=B(1,4.9),B(1,6); q.stunned=9999; g=new(z,q); p=put(g,1,4,'shadowshroom'); run(g,3); a=z.poisoned; ok('shadow-shroom poisons the zombie that ate it',g.grid[1][4] is None and z.poisoned==300 and q.poisoned==0 and not z.contagious); h=z.health; run(g,10); ok(f'30 damage a second ({h-z.health:.0f} in 10 s)',abs(h-z.health-300)<1e-6); z.x=8.9; run(g,30); ok('for 30 s: 900 in all',abs(lost(z)[0]-900)<=0 and z.poisoned==0)
def spread(power):
    zs=[B(1,4.9,'basic',190),B(0,5.5),B(2,5.9),B(1,7.1),B(3,4.9)]; g=new(*zs); [setattr(z,'stunned',9999) for z in zs[1:]]; p=put(g,1,4,'shadowshroom'); p.health=10; power and put(g,2,3,'moonflower'); g.tick(); zs[0].stunned=9999
    while zs[0] in g.zombies: g.tick()
    return [z.poisoned for z in zs[1:]]
a=spread(False),spread(True); ok(f'with power it spreads for the time that was left {a}',a[0]==[0]*4 and a[1][0]==a[1][1]>230 and a[1][2:]==[0,0])

zs=[B(1,5),B(0,5.5),B(2,4.2),B(1,6.9),B(3,5)]; [setattr(z,'stunned',9999) for z in zs]; g=new(*zs); p=put(g,1,2,'dusklobber'); run(g,2.5); ok(f'dusk lobber: 30, and 25 around it {lost(*zs)}',lost(*zs)==[30,25,25,25,0]); run(g,2.9); ok('every 2.9 s',lost(zs[0])==[60])
zs=[B(0,8),B(1,8)]; g=new(*zs); p=put(g,1,2,'dusklobber'); g.tick(); a=[q.row for q in g.projectiles]; put(g,2,1,'moonflower'); p.timer=0; g.projectiles=[]; g.tick(); b=[q.row for q in g.projectiles]; ok(f'with power also in the rows next to it that have a zombie {a} {b}',a==[1] and b==[0,1])

def grim(power,first=2):
    zs=[B(1,8,'conehead',560),B(1,3,'buckethead',1200),B(1,6),B(1,7,'basic',190),B(0,5)]; [setattr(z,'stunned',9999) for z in zs]; g=new(*zs); power and put(g,2,3,'moonflower'); p=put(g,1,4,'grimrose'); g.tick(); return g,zs,p
g,zs,p=grim(False); ok('grimrose takes the strongest zombie in its row and disappears',zs[2] not in g.zombies and len(g.zombies)==4 and g.grid[1][4] is None)
g,zs,p=grim(True); a=len(g.zombies),g.grid[1][4] is p; run(g,1.9); b=len(g.zombies); g.tick(); c=len(g.zombies); run(g,2); ok(f'with power three, 2 s apart {a[0],b,c,len(g.zombies)}',a==(4,True) and (b,c)==(4,3) and g.zombies==[zs[3],zs[4]] and g.grid[1][4] is None)
g=new(B(0,8)); p=put(g,1,4,'grimrose'); run(g,5); ok('waits while its row is empty',g.grid[1][4] is p and p.count==0)
g,zs,p=grim(True); p.health=5; z=B(1,4.9); g.zombies.append(z); run(g,1); ok('zombies eating it do not stop it',z.eating and p.health==1 and g.grid[1][4] is p)
