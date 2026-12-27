def check(ok,new):
    lawn=new(jam='punk'); g=lawn.game; a,b=lawn.put(2,4,'wallnut'),lawn.put(2,3,'peashooter'); z=lawn.add('punk',x=4.9); lawn.run(.2); ok('kicks a plant to the next free tile',g.grid[2][2] is a and g.grid[2][3] is b)
    for col in (0,1): lawn.put(2,col,'sunflower')
    lawn.run(4); ok('or off the lawn when there is none',b not in g.plants)
    lawn=new(jam='pop'); g=lawn.game; a=lawn.put(2,4,'wallnut'); z=lawn.add('punk',x=4.9); lawn.run(1); ok('he only eats while other music plays',g.grid[2][4] is a and a.health<a.max_health)
    lawn.put(2,2,'magnetshroom'); lawn.run(1); ok('Magnet-shroom pulls off his head',z not in g.zombies)
