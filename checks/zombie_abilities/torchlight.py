def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('torchlight',x=5.2); lawn.put(2,4,'tallnut'); lawn.put(2,3,'spikeweed'); lawn.run(1.5); ok('burns a plant at once',g.grid[2][4] is None)
    lawn=new(); g=lawn.game; z=lawn.add('torchlight',x=4.9); g.chill(z,1); wall=lawn.put(2,4,'wallnut'); lawn.run(1); ok('eats like others once something cold put the torch out',0<wall.health<wall.max_health and z.eating)
    g.damage(z,1,thaws=True); lawn.run(.3); ok('fire lights it again',g.grid[2][4] is None)
    lawn=new(); g=lawn.game; z=lawn.add('torchlight',x=4.9); lawn.put(2,4,'spikeweed'); lawn.run(1); ok('does not burn what zombies walk over',g.grid[2][4] is not None)
