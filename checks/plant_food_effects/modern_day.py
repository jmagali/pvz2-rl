from fed_plants import fed,lost
def check(ok,new):
    lawn=new('modern_day'); g=lawn.game; p=lawn.put(2,2,'moonflower'); lawn.put(2,3,'nightshade'); g.plant_food=1; g.feed(2,2); ok('Moonflower gives as much sun as usual, and 1000 armor',g.sun==9999+50 and p.armor==1000)
    lawn,g,p,zs=fed(new,'modern_day','nightshade',zombies=[(2,6)],run=5); ok(f'Nightshade: three leaves of 600 {lost(zs)}',lost(zs)==[1800]); z=lawn.add('buckethead',2,3.2); z.stunned=999; h=z.health; lawn.run(.2); ok('and stronger slaps from then on',h-z.health==600)
    lawn,g,p,zs=fed(new,'modern_day','shadowshroom',zombies=[(0,8),(4,1)]); g.poison(zs[0],10,0); lawn.run(1.1); ok(f'Shadow-shroom poisons everyone, or hurts who is poisoned already {lost(zs)}',lost(zs)[0]==900 and not zs[0].poisoned and zs[1].poison==30)
    lawn,g,p,zs=fed(new,'modern_day','dusklobber',zombies=[(0,8),(4,1)],run=.9); ok(f'Dusk Lobber: buds of 310 {lost(zs)}',lost(zs)==[310,310])
    lawn=new('modern_day'); g=lawn.game; p=lawn.put(2,2,'grimrose'); a,b=lawn.add('basic',0),lawn.add('buckethead',4); g.plant_food=1; g.feed(2,2); g.tick(); ok('Grimrose takes the strongest of the whole lawn, and stays',g.zombies==[a] and p in g.plants)
