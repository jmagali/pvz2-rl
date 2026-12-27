from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'frostbite_caves','pepperpult',zombies=[(0,8),(4,1),(2,5),(1,3)],run=.9); ok(f'Pepper-pult hits three zombies {lost(zs)}',sorted(x>=310 for x in lost(zs))==[False,True,True,True])
    lawn,g,p,zs=fed(new,'frostbite_caves','chardguard',zombies=[(1,3.1),(3,4.5),(2,6)]); ok(f'Chard Guard throws back 2 x 3 tiles {lost(zs)}',lost(zs)==[60,60,0] and zs[0].x>6 and p.count==3)
    lawn,g,p,zs=fed(new,'frostbite_caves','stunion'); a=lawn.add('basic',1,5.5); b=lawn.add('basic',2,7.5); g.plant_food=1; g.feed(2,2); ok('Stunion stuns 3 x 4 tiles for 18 s, and stays',a.stunned==180 and not b.stunned and p in g.plants)
    lawn,g,p,zs=fed(new,'frostbite_caves','rotobaga',col=4,zombies=[(1,5.2),(3,3.2),(2,6)],run=6); ok(f'Rotobaga shoots along the diagonals {lost(zs)}',lost(zs)[0]>=210 and lost(zs)[1]>=210 and not lost(zs)[2])
