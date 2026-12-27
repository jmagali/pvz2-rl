def check(ok,new):
    lawn=new(); g=lawn.game; pea=lawn.put(2,0,'peashooter'); front=lawn.put(2,2,'wallnut'); z=lawn.add('jester',x=6.0); lawn.run(7); ok('sends peas back to the first plant',z.health==420 and front.health<front.max_health and pea.health==pea.max_health)
    g.stun(z,5); g.projectiles=[]; lawn.run(4.5); ok('not while he is stunned',z.health<420)
    lawn=new(); g=lawn.game; z=lawn.add('jester',x=2.5); lawn.put(2,1,'fumeshroom'); lawn.run(1); ok('fumes hurt him',z.health<420)
