from simulation.pieces import Grave
from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'ancient_egypt','repeater',zombies=[(2,5)],run=3.9); a=lost(zs); lawn.run(4); ok(f'Repeater: 90 peas and a giant one, {lost(zs)[0]} in all',a[0]<=1800 and 2400<=lost(zs)[0]<=2500)
    lawn,g,p,zs=fed(new,'ancient_egypt','bloomerang',zombies=[(2,5),(2,0),(0,2.1),(4,2.1),(1,4)],run=3.2); ok(f'Bloomerang hits everything in a plus 32 times {lost(zs)}',lost(zs)==[1280]*4+[0])
    lawn,g,p,zs=fed(new,'ancient_egypt','bonkchoy',zombies=[(1,3),(3,1.5),(2,5)],run=2.5); ok(f'Bonk Choy: 1500 in 3 x 3 {lost(zs)}',lost(zs)==[1500,1500,0])
    lawn=new('modern_day'); g=lawn.game; a,b=lawn.add('basic',0),lawn.add('balloon',1); lawn.put(2,2,'iceberglettuce'); g.plant_food=1; g.feed(2,2); ok('Iceberg Lettuce freezes everyone on the ground for 10 s, and stays',a.frozen==100 and not b.frozen and g.grid[2][2])
    lawn,g,p,zs=fed(new,'ancient_egypt','twinsunflower'); ok('Twin Sunflower gives 250 sun',g.sun==9999+250)
    lawn=new('ancient_egypt'); g=lawn.game; g.graves[2,6]=Grave(2,6); lawn.put(2,2,'repeater'); g.plant_food=1; g.feed(2,2); lawn.run(6); ok('graves are hit too',(2,6) not in g.graves)
