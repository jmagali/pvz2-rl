def check(ok,new):
    lawn=new(); g=lawn.game; wall=lawn.put(2,2,'wallnut'); z=lawn.add('super_fan_imp',x=2.9); g.tick(); ok('explodes at a plant close to the house, for 301 damage',wall.max_health-wall.health==301 and z not in g.zombies)
    wall=lawn.put(2,5,'wallnut'); z=lawn.add('super_fan_imp',x=5.9); lawn.run(1); ok('and eats the ones further away',z in g.zombies and z.eating)
