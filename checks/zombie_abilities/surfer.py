def check(ok,new):
    lawn=new(tide=4); g=lawn.game; lawn.put(2,6,'wallnut'); target=lawn.put(2,3,'wallnut'); lawn.put(2,2,'peashooter'); z=lawn.add('surfer'); lawn.run(2.4); ok('surfs quickly past plants in the water',z.x<5 and g.grid[2][6] is not None)
    lawn.run(5); board=[b for b in g.zombies if b.name=='surfboard']; ok('slams his board onto the first plant on land',g.grid[2][3] is None and len(board)==1 and z.stage==1 and z.health<=350)
