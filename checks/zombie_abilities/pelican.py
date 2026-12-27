def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('pelican',x=5.5); lawn.put(2,4,'spikeweed'); lawn.put(2,5,'iceberglettuce'); lawn.run(2); ok('flies over low plants without a scratch',(z.x<4 or not z.eating) and z.health==270 and g.grid[2][5] is not None)
    lawn=new(); g=lawn.game; z=lawn.add('pelican',x=4.9); wall=lawn.put(2,4,'wallnut'); lawn.run(1); ok('but eats the others',z.eating and wall.health<wall.max_health)
    g.stun(z,1,butter=True); g.tick(); ok('butter brings it down',z not in g.zombies)
