def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('chicken',x=8.0); lawn.run(1); ok('two tiles per second',abs(z.x-6)<1e-6); lawn.put(2,0,'peashooter'); lawn.run(2.5); ok('and any hit is enough',not g.zombies)
