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

a,b=B(2,4.5,'basic',50),B(2,5.); b.frozen=30; g=G(a,b); put(g,2,4,'hypnoshroom'); run(g,2.9); early=a.charmed; run(g,.1); ok('hypno-shroom: who eats it changes sides at 190 health, and it is used up',not early and g.allies==[a] and g.zombies==[b] and g.grid[2][4] is None); x=a.x; run(g,1); ok('hypno-shroom: they fight',a.eating and b.eating and a.health<190 and b.health<1290)
a=B(2,4.5,'conehead',560); g=G(a); put(g,2,4,'hypnoshroom'); run(g,3); x=a.x; ok('hypno-shroom does not repair or remove armour',g.allies==[a] and a.health==560 and not g.zombies); run(g,1); ok('hypno-shroom: it walks to the right',abs(a.x-x-.2)<1e-6)

def shots(g,s):
    seen=[]
    for _ in range(round(s*10)):
        old=list(g.projectiles); g.tick(); seen+=[p for p in g.projectiles if p not in old]
    return len(seen)
z=B(2,9.,h=9999); g=G(z); p=put(g,2,0,'peanut'); a=shots(g,2.6); p.health=2001; b=shots(g,2.6); ok('pea-nut shoots every 1.3 s',p.max_health==4000 and a==2 and b==2 and g.look(p)==0)
p.timer=0; p.health=2000; ok('pea-nut shoots half as often after losing 2000 health',shots(g,5.2)==2 and g.look(p)==1)
z=B(2,5.); g=G(z); put(g,2,3,'peanut'); run(g,1.2); ok('pea-nut does 20',z.health==1270)
g=G(B(2,2.),B(1,8.)); put(g,2,4,'peanut'); ok('pea-nut only shoots ahead in its lane',shots(g,3)==0)

a,b,c=B(0,2.),B(4,3.),B(2,5.); g=G(a,b,c); put(g,2,4,'homingthistle'); run(g,1.8); ok(f'homing thistle hits the zombie closest to the house, behind it and in another lane {lost(a,b,c)}',lost(a,b,c)==[40,0,0] and not g.projectiles); run(g,1.9); ok('homing thistle shoots every 1.9 s',lost(a,b,c)==[80,0,0])
a,b=B(4,3.),B(0,6.); g=G(a,b); put(g,2,8,'homingthistle'); run(g,.6); s=g.projectiles[0]; a.health=0; run(g,1.2); ok('homing thistle picks a new target when the old one is gone',lost(b)==[40] and s not in g.projectiles)
a=B(4,1.); g=G(a); g.mowers[4]=None; put(g,0,8,'homingthistle'); run(g,.5); g.zombies=[]; g.tick(); ok('homing thistle: shots disappear without zombies',not g.projectiles)
a=B(4,1.); g=G(a); p=put(g,0,8,'homingthistle'); g.tick(); s=g.projectiles[0]; s.expires=g.ticks+3; run(g,.2); n=s in g.projectiles; g.tick(); ok('homing thistle: shots do not fly forever',n and s not in g.projectiles)
g=G(); put(g,0,8,'homingthistle'); run(g,3); ok('homing thistle waits without zombies',not g.projectiles)

zs=[B(2,3.4,h=9999),B(2,6.9,h=9999),B(2,2.,h=9999),B(2,7.5,h=9999),B(1,4.5,h=9999)]; g=G(*zs); p=put(g,2,4,'ghostpepper'); ok('ghost pepper is calm at first',g.look(p)==0); g.tick(); ok(f'ghost pepper hurts its tile, 1 behind and 2 ahead {lost(*zs,h=9999)}',lost(*zs,h=9999)==[30,30,0,0,0] and g.look(p)==1)
z=B(2,5.5,h=9999); g=G(z); put(g,2,4,'ghostpepper'); run(g,9.9); a=9999-z.health; z.x=4.5; w,v=B(1,5.),B(1,6.5); g.zombies+=[w,v]; run(g,.1); ok(f'ghost pepper: 30 every 0.5 s, then 450 in 3x3 after 10 s ({a}, {9999-z.health})',a==600 and lost(z,h=9999)==[600] and g.grid[2][4]); g.tick(); ok('ghost pepper is used up',lost(z,h=9999)==[1050] and lost(w,v)==[450,0] and g.grid[2][4] is None)
z=B(2,4.5); g=G(z); p=put(g,2,4,'ghostpepper'); run(g,2); ok('zombies walk through ghost pepper',abs(z.x-4.1)<1e-6 and p.health==300 and lost(z)==[120])
g=G(); p=put(g,2,4,'ghostpepper'); run(g,20); ok('ghost pepper waits for its first zombie',g.grid[2][4] is p and p.count==20)

zs=[B(1,5.),B(1,5.4),B(1,5.9),B(3,5.5),B(3,5.6)]; far=[B(0,5.5),B(1,6.05),B(1,4.95),B(4,5.5)]; g=G(*zs,*far); p=put(g,2,4,'sweetpotato'); g._sort_zombies(); g.plant_types[p.type]['act'](g,p); ok('sweet potato pulls every zombie beside the tile in front of it',all(z.row==2 for z in zs) and [z.row for z in far]==[0,1,1,4]); ok('sweet potato: none is skipped or doubled',sorted(map(id,(z for r in g.in_row for z in r)))==sorted(map(id,g.zombies)) and all(z.row==r for r in range(5) for z in g.in_row[r]))
z=B(1,5.5); g=G(z); p=put(g,2,4,'sweetpotato'); run(g,3.5); ok('sweet potato is eaten by the zombies it pulls',z.row==2 and z.eating and 3850<=p.health<4000 and p.max_health==4000)
z=B(1,5.5); g=G(z); put(g,1,4,'sweetpotato'); put(g,2,4,'sweetpotato'); put(g,0,4,'sweetpotato'); run(g,1); ok('sweet potatoes do not fight over a zombie',z.row==1)

z=B(2,4.9); g=G(z); put(g,2,0,'sapfling'); run(g,1.7); t=g.ticks; ok('sap-fling does no damage and leaves sap under the zombie',z.health==1290 and list(g.ground)==[('sap',2,4)]); g.grid[2][0]=None; g.projectiles=[]; run(g,.1); x=z.x; run(g,1); ok('sap halves the speed',abs(x-z.x-.1)<1e-6); z.x=2.; run(g,.2); x=z.x; run(g,1); ok('but only on the puddle',abs(x-z.x-.2)<1e-6); left=g.ground['sap',2,4].ticks; run(g,left/10-.1); a=len(g.ground); g.tick(); ok('sap is gone after 7 s',a==1 and not g.ground)
g=G(); i=N['sapfling']; g.cover('sap',2,4,i,7); run(g,6.9); a=len(g.ground); g.tick(); ok('sap lies for 7 s, and plants can go on it',a==1 and not g.ground and g.is_free(2,4))
z=B(2,4.9); g=G(z); put(g,2,0,'sapfling'); n=[]; [(run(g,.1),n.extend(p for p in g.projectiles if p not in n)) for _ in range(59)]; ok('sap-fling throws every 2.9 s',len(n)==3)

z=B(2,3.); g=G(z); z.frozen=z.chilled=99; put(g,2,1,'firepeashooter'); run(g,1.1); ok('fire peashooter does 40 and melts ice',z.health==1250 and not z.frozen and not z.chilled); run(g,1.3); ok('fire peashooter shoots every 1.4 s',z.health==1210)

a,b,c=B(2,1.),B(2,6.),B(1,3.); g=G(a,b,c); wall=put(g,2,0,'wallnut'); put(g,2,4,'hurrikale'); ok('hurrikale is used up at once',g.grid[2][4] is None); run(g,1.5); ok('hurrikale pushes gradually',abs(a.x-3.5)<1e-6 and not a.eating); run(g,1.5); ok(f'hurrikale: 5 tiles in 3 s, not off the lawn, only its lane ({a.x:.2f}, {b.x:.2f}, {c.x:.2f})',abs(a.x-6)<1e-6 and b.x==9 and abs(c.x-2.4)<1e-6 and a.chilled==80); run(g,8); ok('hurrikale: chilled for 8 s after that',abs(a.x-5.2)<1e-6 and not a.chilled); run(g,1); ok('hurrikale: then at full speed',abs(a.x-5)<1e-6)
z=B(2,3.5); g=G(z); p=put(g,2,3,'wallnut'); run(g,1); h=p.health; put(g,2,8,'hurrikale'); run(g,.3); ok('hurrikale: zombies do not eat while they are blown away',h<4000 and p.health==h and not z.eating)

zs=[B(2,4.99),B(2,5.5),B(1,3.5),B(3,5.9),B(2,6.2),B(0,4.5)]; g=G(*zs); put(g,2,4,'lavaguava'); g.tick(); ok(f'lava guava: 200 in 3x3 when it is touched, and used up {lost(*zs)}',lost(*zs)==[200,200,200,200,0,0] and g.grid[2][4] is None); ok('nothing can be planted on lava',g.has_patch('lava',2,4) and not g.can_place(2,4,0) and g.is_free(2,5))
g.zombies=[z:=B(2,4.5),w:=B(2,8.5)]; z.frozen=w.frozen=999; run(g,1); a=1290-z.health; run(g,10.9); n=len(g.ground); g.tick(); b=1290-z.health; ok(f'lava does 20 a second for 12 s ({a:.0f}, {b:.0f})',abs(a-20)<1e-6 and abs(b-240)<1e-6 and n==1 and not g.ground and g.is_free(2,4) and w.health==1290); run(g,1); ok('and then no more',1290-z.health==b)

zs=[B(2,4.99),B(1,3.5),B(3,5.5),B(3,4.5),B(2,6.2),B(0,4.5)]; zs[2].frozen=50; g=G(*zs); g.stun(zs[3],5,butter=True); put(g,2,4,'shrinkingviolet'); g.tick(); ok('shrinking violet shrinks 3x3 when touched, but not frozen or stunned zombies, and is used up',[z.weakness for z in zs]==[2,2,1,1,1,1] and [z.bite for z in zs]==[.5,.5,1,1,1,1] and lost(*zs)==[0]*6 and g.grid[2][4] is None)
z=zs[0]; x=z.x; run(g,1.9); a=z.x; run(g,.2); ok('shrunk zombies stand still for 2 s',a==x and z.x<x); g.damage(z,100); ok('shrunk zombies take double damage, for good',z.health==1090); z.x=4.5; p=put(g,2,4,'wallnut'); run(g,1); ok(f'shrunk zombies eat half as fast ({4000-p.health:.0f} a second)',abs(3950-p.health)<1e-6)

a,b,c=B(2,4.5),B(2,4.99),B(1,4.5); g=G(a,b,c); p=put(g,2,4,'electriccurrant'); g.tick(); ok(f'electric currant does 48 on its tile and pushes back 0.5 {lost(a,b,c)}',lost(a,b,c)==[48,48,0] and 4.9<a.x<=5 and p.max_health==200); a.frozen=b.frozen=c.frozen=999; run(g,1.4); n=lost(a); g.tick(); ok('electric currant: again after 1.5 s',n==[48] and lost(a)==[96])
F=lambda r,x:B(r,x); zs=[F(1,4.5),F(2,4.9),F(1,5.2),F(1,3.1),F(4,4.5),F(3,4.5)]; g=G(*zs)
for z in zs: z.frozen=999
p,q=put(g,0,4,'electriccurrant'),put(g,3,4,'electriccurrant'); run(g,.9); n=lost(*zs)[:5]; g.tick(); run(g,.9); ok(f'electric currant: a fence of 40 between two in a column, after 1 s {lost(*zs)}',n==[0]*5 and lost(*zs)[:5]==[40,40,0,0,0] and lost(zs[5])[0]%48==0); run(g,3); ok('electric currant: the fence hits every second',lost(zs[0],zs[1])==[160,160] and zs[0].x==4.5); g.remove(3,4); run(g,2); ok('electric currant: no fence without the other one',lost(zs[0])==[160])
zs=[F(2,4.5),F(2,7.5),F(2,.3),F(1,4.5)]; g=G(*zs)
for z in zs: z.frozen=999
[put(g,2,c,'electriccurrant') for c in (1,3,6)]; run(g,1); ok(f'electric currant: fences in a row, once per zombie {lost(*zs)}',lost(*zs)==[40,0,0,0]); ok('electric currant: one fence for each pair of neighbours',sum(e.kind=='lightning' and e.total==10 for e in g.effects)==2)

def kiwi(health,count):
    zs=[B(2,4.5),B(2,5.5),B(1,3.5),B(2,6.9),B(0,2.5),B(4,4.5),B(2,7.5)]; g=G(*zs); p=put(g,2,4,'kiwibeast'); p.health,p.count=health,count; g.tick(); return lost(*zs),p,g
a=[kiwi(*s)[0] for s in ((2000,1),(1700,2),(1000,3))]; ok(f'kiwibeast: 40 on its tile, 50 in 3x3, 70 in 5x5 {a}',a==[[40,0,0,0,0,0,0],[50,50,50,0,0,0,0],[70,70,70,70,70,70,0]])
z=B(2,4.5,h=9999); g=G(z); p=put(g,2,4,'kiwibeast'); ok('kiwibeast starts small',g.look(p)==0 and p.max_health==2000); run(g,2); n=9999-z.health; g.tick(); ok('kiwibeast attacks every 2 s',n==40 and 9999-z.health==80); run(g,.8); ok('kiwibeast is small until it has lost 300',p.count==1 and p.health==1710)
w=B(2,4.6,h=9999); w.frozen=1; g.zombies.append(w); run(g,.1); ok(f'kiwibeast grows, and pushes back who eats it by 1 tile ({z.x:.2f})',p.count==2 and p.health==1700 and abs(z.x-5.5)<1e-6 and g.look(p)==1)
z.x=w.x=4.5; run(g,3.5); ok('kiwibeast grows a second time after 1000',p.count==3 and p.health==1000 and g.look(p)==2 and z.x>=5.4 and w.x>=5.4)
