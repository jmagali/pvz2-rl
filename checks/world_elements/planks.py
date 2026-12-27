def check(ok,Lawn,levels):
    lawn=Lawn('pirate_seas',elements={'planks':[1,3]}); g=lawn.game; n=g.plant_names.index; g.sun=9999
    ok('nothing can be planted in the water',not g.fits(0,5,n('peashooter')) and g.fits(0,4,n('peashooter')))
    ok('planks hold plants, but not the ones from below the ground',g.fits(1,5,n('peashooter')) and not g.fits(1,5,n('potatomine')) and g.fits(1,4,n('potatomine')))
    t=g.tiles_for(n('potatomine')); ok('the AI is told the same',t[1][4] and not t[1][5] and not t[0][5])
    walker,wet,gull,swash=lawn.add('basic',1),lawn.add('basic',0),lawn.add('seagull',0),lawn.add('swashbuckler',2); cannon=lawn.add('imp_cannon',4); lawn.run(3)
    ok('zombies in the water are gone, others are not',wet not in g.zombies and all(z in g.zombies for z in (walker,gull,swash,cannon)))
    z=lawn.add('basic',2,4.5); g.push_back(z,1); lawn.run(.2); ok('pushing one into it works too',z not in g.zombies)
    z=lawn.add('basic',1,6.5); g.move_row(z,2); ok('nobody goes to the water by himself',z.row==1)
    right=all(s['zombie'] in ('seagull','swashbuckler','imp_cannon') or s['row'] in l['planks'] for l in levels['pirate_seas'] for s in l['spawns'])
    ok('zombies that walk only come on planks',right)
