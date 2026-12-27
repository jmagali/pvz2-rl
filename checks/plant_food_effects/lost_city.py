from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'lost_city','redstinger',zombies=[(2,4),(2,8),(1,4)],run=3); ok(f'Red Stinger: 690 to its row, and slows it {lost(zs)}',lost(zs)==[690,690,0] and zs[0].slowed)
    lawn,g,p,zs=fed(new,'lost_city','akee',zombies=[(0,5),(4,7),(2,5),(2,6.5)]); g.lose(p); lawn.run(2.4); ok(f'A.K.E.E.: a seed of 450 for every row, 50 less after each bounce {lost(zs)}',lost(zs)==[450,450,450,400])
    lawn,g,p,zs=fed(new,'lost_city','endurian'); z=lawn.add('buckethead',2,2.9); h=z.health; lawn.run(1); ok(f'Endurian: 6000 armor and bigger spikes: {h-z.health:.0f}',5890<=p.armor<=5910 and abs(h-z.health-40)<1e-6); p.armor=0; h=z.health; lawn.run(1); ok('until the armor is gone',abs(h-z.health-20)<1e-6)
    lawn,g,p,zs=fed(new,'lost_city','stallia',zombies=[(0,8),(4,0)]); ok('Stallia slows everyone for 18 s, and stays',all(z.slowed==180 for z in zs) and p in g.plants)
