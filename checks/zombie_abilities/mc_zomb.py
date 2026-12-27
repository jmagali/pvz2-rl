def check(ok,new):
    lawn=new(jam='rap'); g=lawn.game; plants=[lawn.put(r,c,'wallnut') for r,c in ((1,4),(2,4),(3,5),(2,2))]; z=lawn.add('mc_zomb',x=5.5); lawn.run(.2); ok('hits all plants around him with 2001',[p.max_health-p.health for p in plants]==[2001,2001,2001,0]); lawn.run(2); ok('and again after 2 seconds',plants[0] not in g.plants)
    lawn=new(jam='punk'); a=lawn.put(2,4,'wallnut'); lawn.add('mc_zomb',x=5.5); lawn.run(.5); ok('only while rap plays',a.health==a.max_health)
