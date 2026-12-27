from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'modern_day','squash',zombies=[(0,8),(4,5),(4,5.1),(1,8)],run=1.8); ok(f'Squash jumps on the strongest tiles and back {lost(zs)}',lost(zs)==[1800]*3+[0] and p in g.plants)
    lawn,g,p,zs=fed(new,'modern_day','hypnoshroom'); z=lawn.add('basic',2,2.9); lawn.run(4); ok('Hypno-shroom makes a Gargantuar that fights for us',z in g.allies and z.name=='modern_gargantuar' and z.health==g.zombie_types['modern_gargantuar']['max_health'])
    lawn,g,p,zs=fed(new,'modern_day','peanut',zombies=[(2,5)],run=5); ok(f'Pea-nut: 60 peas and 4000 armor {lost(zs)}',1200<=lost(zs)[0]<=1300 and p.armor==4000)
    lawn,g,p,zs=fed(new,'modern_day','homingthistle',zombies=[(0,8),(4,1)],run=6); ok(f'Homing Thistle: 10 needles of 240 {lost(zs)}',2400<=sum(lost(zs))<=2600)
    lawn,g,p,zs=fed(new,'modern_day','ghostpepper',zombies=[(1,3),(3,4.5),(2,7)],run=3.5); ok(f'Ghost Pepper: 1120 around it {lost(zs)}',lost(zs)==[1120,1120,0] and p.count==g.plant_types[p.type]['count'])
    lawn,g,p,zs=fed(new,'modern_day','sweetpotato',zombies=[(1,3),(3,5.5),(1,8),(0,3)]); ok('Sweet Potato pulls zombies into its row',[z.row for z in zs]==[2,2,1,0])
    lawn,g,p,zs=fed(new,'modern_day','sapfling'); ok('Sap-fling leaves 20 puddles for 15 s',sum(q.kind=='sap' for q in g.ground.values())==20); lawn.run(15); ok('and then they are gone',not g.ground)
    lawn,g,p,zs=fed(new,'modern_day','firepeashooter',zombies=[(2,5),(2,8)],run=3); ok(f'Fire Peashooter: 8 times 225 {lost(zs)}',lost(zs)==[1800,1800])
    lawn,g,p,zs=fed(new,'modern_day','lavaguava',zombies=[(2,5.1),(1,5)],run=12); ok(f'Lava Guava burns its row for 900 {lost(zs)}',abs(lost(zs)[0]-900)<=8 and not lost(zs)[1] and p in g.plants); f=lawn.add('balloon',2,5); h=f.health; lawn.game.feed(2,2); lawn.run(1); ok('but not what flies',f.health==h)
    lawn=new('modern_day'); g=lawn.game; p=lawn.put(2,2,'shrinkingviolet'); zs=[lawn.add('basic',r) for r in range(5)]; g.plant_food=1; g.feed(2,2); ok('Shrinking Violet shrinks everyone, and stays',all(z.weakness==2 for z in zs) and p in g.plants)
    lawn=new('modern_day'); g=lawn.game; a,b=lawn.put(2,1,'electriccurrant'),lawn.put(2,5,'electriccurrant'); z=lawn.add('buckethead',2,3); z.stunned=999; z.health=9999; g.plant_food=1; g.feed(2,5); lawn.run(g.plant_types[a.type]['fence_interval']*10); ok(f'Electric Currant: stronger fences {9999-z.health}',9999-z.health==800)
    lawn,g,p,zs=fed(new,'modern_day','kiwibeast',zombies=[(1,3),(2,5)],run=1.4); ok(f'Kiwibeast grows up and stomps three times {lost(zs)}',lost(zs)==[1050,0] and g.look(p)==2)
