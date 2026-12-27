from simulation.pieces import Grave
from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'wild_west','splitpea',col=4,zombies=[(2,7),(2,1)],run=9); ok(f'Split Pea: 60 peas ahead, and 90 with a giant one behind {lost(zs)}',1200<=lost(zs)[0]<=1400 and 2400<=lost(zs)[1]<=2700)
    lawn,g,p,zs=fed(new,'wild_west','chilibean'); ok('Chili Bean makes 3 copies',sum(q.type==p.type for q in g.plants)==4)
    lawn,g,p,zs=fed(new,'wild_west','peapod',zombies=[(2,4)],run=3.2); ok(f'Pea Pod: 5 big peas of 400 {lost(zs)}',2000<=lost(zs)[0]<=2060)
    lawn,g,p,zs=fed(new,'wild_west','lightningreed',zombies=[(4,8)]); g.lose(p); lawn.run(16); ok(f'the cloud of Lightning Reed: 160 a second for 15 s, also without the plant {lost(zs)}',abs(lost(zs)[0]-2400)<=1)
    lawn,g,p,zs=fed(new,'wild_west','lightningreed'); g.lose(p); a=lawn.add('basic',0); a.stunned=999; lawn.run(3); b=lawn.add('basic',4); b.stunned=999; lawn.run(3); ok('and it moves on when a zombie dies',not g.zombies)
    lawn,g,p,zs=fed(new,'wild_west','melonpult',zombies=[(0,8),(4,1)],run=3.7); ok(f'Melon-pult: 4 volleys of 200 {lost(zs)}',lost(zs)==[800,800])
    lawn,g,p,zs=fed(new,'wild_west','wintermelon',zombies=[(0,8),(0,8.2)],run=3.7); ok(f'Winter Melon also splashes and chills {lost(zs)}',lost(zs)==[880,880] and all(z.chilled for z in zs))
    lawn,g,p,zs=fed(new,'wild_west','tallnut'); ok('Tall-nut gets 12000 armor',p.armor==12000)
    lawn=new('ancient_egypt'); g=lawn.game; lawn.put(1,1,'melonpult'); g.graves[2,6]=Grave(2,6); g.plant_food=1; g.feed(1,1); lawn.run(.2); g.graves.pop((2,6)); lawn.run(4); ok('melons that fall where a grave just disappeared do nothing',not g.graves)
