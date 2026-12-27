def check(ok,new):
    lawn=new(); z=lawn.add('jurassic_gargantuar',x=4.5); lawn.put(2,4,'wallnut'); most=z.health; lawn.run(1.6); ok('smashes any plant with one blow',lawn.game.grid[2][4] is None)
    nut=lawn.put(4,4,'primalwallnut'); lawn.add('jurassic_gargantuar',row=4,x=4.5); lawn.run(1.6); ok('Primal Wall-nut survives it',nut.max_health-nut.health in (1500,3000))
    spike=lawn.put(1,4,'spikerock'); y=lawn.add('jurassic_gargantuar',row=1,x=4.5); lawn.run(1); lawn.put(3,4,'spikeweed'); w=lawn.add('jurassic_gargantuar',row=3,x=4.5); lawn.run(1.6); ok('also what others walk over, but Spikerock lasts for more than one blow',lawn.game.grid[3][4] is None and lawn.game.grid[1][4] is spike)
    z.health=most*0.5+1; lawn.game.tick(); before=lawn.names().count('jurassic_imp'); z.health=most*0.5; lawn.game.tick(); ok('throws an imp then, and not earlier',before==0 and lawn.names().count('jurassic_imp')==1)
    lawn.run(1.5); imp=next(i for i in lawn.game.zombies if i.name=='jurassic_imp'); ok('which lands in the third column',2-.5<imp.x<=2.21 and imp.flight is None)
