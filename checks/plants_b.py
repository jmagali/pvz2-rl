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
# The seconds between its attacks, over 20 s
def gaps(g,plant):
    starts=[]
    for _ in range(200):
        g.tick()
        if plant.timer==to_ticks(g.plant_types[plant.type]['attack_interval']): starts.append(g.ticks)
    return {(b-a)/10 for a,b in zip(starts,starts[1:])}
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

stats('magnetshroom',100,15,300)
a,b,c,d,e=B(2,6),B(0,6),B(2,7.2),B(2,5,'conehead',560),B(4,5.8,health=190); g=new(a,b,c,d,e); g._sort_zombies(); p=put(g,2,3,'magnetshroom'); g.tick()
ok('magnet-shroom: leaves a basic zombie with 190 health, only one at a time',(a.name,a.health)==('basic',190) and lost(b,c)==[0,0] and (b.name,d.name,d.health,e.name)==('buckethead','conehead',560,'buckethead'))
run(g,9.9); n=b.name; asleep=g.is_asleep(p); g.tick(); ok('the next one after 10 s',n=='buckethead' and asleep and (b.name,b.health)==('basic',190)); run(g,15); ok('reaches 3 columns, and only takes buckets that are still there',c.name=='buckethead' and e.name=='buckethead' and not g.projectiles)
for row,x,good in ((0,6.9,True),(4,-.5,True),(3,-.7,False),(2,7.1,False)):
    z=B(row,x); g=new(z); g.mowers=[None]*5; put(g,2,3,'magnetshroom'); g.tick(); ok(f'zombie in row {row} at {x} is {"in" if good else "out of"} range',(z.name=='basic')==good)

stats('bowlingbulb',200,5,300)
z=B(2,3); g=new(z); put(g,2,1,'bowlingbulb'); got=[]
for i in range(100):
    before=len(g.projectiles),z.health; g.tick()
    if z.health<before[1]: got.append((round(before[1]-z.health),i))
ok(f'bowling bulb: 40, 120 and 180 in turn, every 2.1 s {got}',[d for d,_ in got]==[40,120,180,40,120] and {b-a for (_,a),(_,b) in zip(got,got[1:])}=={21})
a,b,c,d,e,f=zs=[B(2,3),B(1,4.5),B(2,6),B(3,8),B(1,2),B(3,5)]; g=new(*zs); p=put(g,2,1,'bowlingbulb'); g.tick(); p.timer=9999; run(g,6); ok(f'bounces to the next lane twice, only further ahead {lost(*zs)}',lost(*zs)==[40,40,40,0,0,0] and not g.projectiles)
zs=[B(0,3),B(1,3.05),B(1,3.4),B(0,3.6)]; g=new(*zs); p=put(g,0,1,'bowlingbulb'); g.tick(); p.timer=9999; run(g,6); ok(f'also when they are close together {lost(*zs)}',sorted(lost(*zs))==[0,40,40,40] and not g.projectiles)
zs=[B(2,3),B(2,3.1),B(2,5)]; g=new(*zs); p=put(g,2,1,'bowlingbulb'); g.tick(); p.timer=9999; run(g,6); ok(f'stops at the first when nobody is next door {lost(*zs)}',sum(lost(*zs))==40)
hits=0
for s in range(200):
    r=np.random.default_rng(s); zs=[B(int(r.integers(1,4)),float(r.uniform(3,8.5)),still=False) for _ in range(3)]; zs[0].row,zs[0].x=2,3.; zs[1].row=1; zs[2].row=2; zs[1].x,zs[2].x=sorted((zs[1].x,zs[2].x)); g=new(*zs); p=put(g,2,1,'bowlingbulb'); g.tick(); p.timer=9999; run(g,6); hits+=lost(*zs)==[40,40,40]
ok(f'walking zombies are hit too ({hits} of 200 times all three)',hits==200)

stats('guacodile',125,5,300)
z=B(2,3); g=new(z); put(g,2,1,'guacodile'); shots=0
for i in range(90):
    before=len(g.projectiles)+lost(z)[0]/20; g.tick(); shots+=len(g.projectiles)+lost(z)[0]/20-before
ok(f'guacodile: a shot of 20 every 1.8 s ({shots:.0f} in 9 s)',near(shots,5) and lost(z)[0]%20==0)
z,near_by,far,passed,other=B(2,4.5,still=False),B(2,4.3),B(2,8),B(2,2),B(1,6); g=new(z,near_by,far,passed,other); p=put(g,2,4,'guacodile'); p.timer=9999; g.tick(); a=g.grid[2][4]; run(g,3); ok(f'one bite and it rushes down the lane, 150 to each it passes {lost(z,near_by,far,passed,other)}',a is None and lost(z,near_by,far,passed,other)==[150,150,150,0,0] and not g.projectiles)
g=new(B(2,4.5,still=False)); p=put(g,2,4,'guacodile'); p.timer=9999; g.tick(); x=g.projectiles[0].x; run(g,1); ok('at 3 cells a second',near(g.projectiles[0].x-x,3))

stats('pepperpult',200,20,300)
a,b,c,d=zs=[B(2,4.5),B(1,5.5),B(3,3.5),B(2,6.5)]; g=new(*zs); [g.freeze(z,99) or g.chill(z,99) for z in zs]; p=put(g,2,1,'pepperpult'); run(g,2.5); ok(f'pepper-pult: 50, and 10 splash in 3x3 {lost(*zs)}',lost(*zs)==[50,10,10,0]); ok('melts ice and chill where it hits',[z.frozen+z.chilled>0 for z in zs]==[False]*3+[True])
g=new(B(2,4.5)); ok('every 2.9 s',gaps(g,put(g,2,1,'pepperpult'))=={2.9})

stats('chardguard',75,15,1500)
a,b,c,d,e=zs=[B(2,4.98,still=False),B(2,5.5),B(2,6.2),B(2,3.5),B(1,5)]; x=[z.x for z in zs]; g=new(*zs); p=put(g,2,4,'chardguard'); g._sort_zombies(); g.plant_types[p.type]['act'](g,p); ok('chard guard: throws all zombies in front back 3.125 tiles, and no others',[round(z.x-y,3) for z,y in zip(zs,x)]==[3.125,3.125,0,0,0] and p.count==2 and g.look(p)==1)
z=B(2,3.9,still=False); g=new(z); p=put(g,2,3,'chardguard'); times=[]
for _ in range(600):
    before=z.x; g.tick()
    if z.x>before: times.append(round(z.x-before,3))
ok(f'three times (minus one step of walking), then it is a wall that gets eaten {times}',times==[3.105]*3 and p.count==0 and z.eating)

stats('stunion',25,20,300)
a,b,c,d=zs=[B(2,x,still=False) for x in (5.6,5.9,6.3)]+[B(1,5,still=False)]; g=new(*zs); p=put(g,2,4,'stunion'); g.tick(); a_waits=g.grid[2][4] is p; run(g,.6); ok(f'stunion: gas in its tile and the next once a zombie is within half a tile {[z.stunned for z in zs]}',a_waits and g.grid[2][4] is None and [z.stunned>0 for z in zs]==[True,True,False,False])
x=a.x; run(g,11.4); y=a.x; run(g,1); ok('stunned for 12 s, and then they walk on',x==y and a.x<y and p.health==300)
z=B(2,5.5,still=False); g=new(z); put(g,2,4,'stunion'); ticks=0
while not ticks or z.stunned: g.tick(); ticks+=1
ok('exactly 12 s',ticks==120)

stats('rotobaga',150,5,300)
zs=[B(1,5.2),B(0,6.2),B(3,2.9),B(4,1.7),B(3,5.2),B(2,6),B(4,4)]; g=new(*zs); p=put(g,2,4,'rotobaga'); g.tick(); p.timer=9999; ok('rotobaga: three shots in each direction with a zombie',sorted((s.speed,s.rise) for s in g.projectiles)==sorted([(1.5,-1.5),(1.5,1.5),(-1.5,1.5)]*3)); run(g,3); ok(f'30 to the first zombie on each diagonal {lost(*zs)}',lost(*zs)==[30,0,30,0,30,0,0] and not g.projectiles)
zs=[B(0,6.2),B(2,6),B(1,7),B(3,4.2)]; g=new(*zs); p=put(g,2,4,'rotobaga'); g.tick(); ok('only in directions that have a zombie',{(s.speed,s.rise) for s in g.projectiles}=={(1.5,-1.5)}); run(g,3); ok(f'also two lanes away {lost(*zs)}',lost(*zs)==[60,0,0,0])
g=new(B(2,6),B(3,8)); p=put(g,2,4,'rotobaga'); run(g,1); ok('waits without a zombie on a diagonal',not g.projectiles and p.timer==0)
g=new(B(1,5.2)); ok('every 1.4 s',gaps(g,put(g,2,4,'rotobaga'))=={1.4})

stats('redstinger',150,5,300)
for col in range(9):
    z=B(2,min(col+1.3,9)); g=new(z); p=put(g,2,col,'redstinger'); run(g,1.95); shots,damage,health=((2,30,300),(1,15,900),(0,0,1500))[col//3]
    ok(f'red stinger in column {col}: {shots} petals of {damage}, {health} health',lost(z)==[shots*damage] and p.health==p.max_health==health and g.look(p)==col//3)
g=new(B(2,3)); ok('every 2 s',gaps(g,put(g,2,1,'redstinger'))=={2})

stats('akee',175,5,300)
zs=[B(2,x) for x in (3,4,6.5,7,8)]+[B(1,4)]; g=new(*zs); p=put(g,2,1,'akee'); g.tick(); p.timer=9999; run(g,4); ok(f'a.k.e.e.: bounces three times, 10 weaker each time {lost(*zs)}',lost(*zs)==[60,50,40,30,0,0] and not g.projectiles)
zs=[B(2,2.5),B(2,7.6)]; g=new(*zs); p=put(g,2,1,'akee'); g.tick(); p.timer=9999; run(g,4); a=lost(*zs); zs=[B(2,2.5),B(2,7.4),B(2,7.4)]; g=new(*zs); p=put(g,2,1,'akee'); g.tick(); p.timer=9999; run(g,4); ok(f'over at most 5 tiles {a} {lost(*zs)}',a==[60,0] and lost(*zs)==[60,50,40])
g=new(B(2,4.5)); ok('every 2.9 s',gaps(g,put(g,2,1,'akee'))=={2.9})

stats('endurian',100,15,3000)
a,b,c=B(2,4.9,still=False),B(2,4.5,still=False),B(2,6); g=new(a,b,c); p=put(g,2,4,'endurian'); run(g,5); ok(f'endurian: 20 a second to each zombie that eats it {lost(a,b,c)}',lost(a,b,c)==[100,100,0] and near(p.health,2000))

stats('stallia',0,20,300)
a,b,c,d,e=zs=[B(2,5.1,still=False),B(1,5.5,still=False),B(3,3.3,still=False),B(2,6.5,still=False),B(0,4,still=False)]; g=new(*zs); p=put(g,2,4,'stallia'); run(g,.4); waits=g.grid[2][4] is p; run(g,.3); ok(f'stallia: used up when a zombie touches it, slows 3x3 {[z.slowed for z in zs]}',waits and g.grid[2][4] is None and [z.slowed>0 for z in zs]==[True,True,True,False,False])
x,y=a.x,d.x; run(g,10); ok(f'to half speed ({x-a.x:.2f} and {y-d.x:.2f} cells in 10 s)',near((x-a.x)*2,y-d.x)); g.damage(a,1,thaws=True); ok('which fire does not end',a.slowed>0); run(g,2); ok('for 12 s',a.slowed==0)

stats('goldleaf',80,50,300)
g=new(); s=9999-80; put(g,2,4,'goldleaf'); a=g.grid[2][4]; run(g,1); ok('gold leaf: used up at once, its tile is gold, and that alone gives no sun',a is None and g.has_patch('gold',2,4) and g.sun==s)
g.recharge=[0]*len(N); ok('not twice on one tile',not g.can_place(2,4,N['goldleaf']) and g.can_place(2,5,N['goldleaf']) and g.can_place(2,4,0))
p=put(g,2,4,'wallnut'); s=g.sun; got=[]
for i in range(601):
    before=g.sun; g.tick()
    if g.sun>before: got.append((g.sun-before,i/10))
ok(f'50 sun when something is planted on it, and every 20 s {got}',got==[(50,0),(50,20),(50,40),(50,60)])
g.lose(p); s=g.sun; run(g,30); ok('nothing while it is empty',g.sun==s); put(g,2,4,'wallnut'); s=g.sun; g.tick(); ok('50 again for the next plant',g.sun==s+50)
g.auto_collect=False; g.lose(g.grid[2][4]); put(g,2,4,'wallnut'); s=g.sun; g.tick(); ok('for a person it lies on the lawn',g.sun==s and [q.amount for q in g.suns]==[50])
