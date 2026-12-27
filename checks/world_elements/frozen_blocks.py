def check(ok,Lawn,levels):
    lawn=Lawn('frostbite_caves',elements={'frozen_blocks':[['sunflower',1,1],['conehead',2,6]]}); g=lawn.game; p=g.grid[1][1]; ok('a plant starts in ice',g.is_frozen(p) and g.ice[1,1].health==600)
    s=g.sun; g.damage_obstacle(g.ice[1,1],600); lawn.run(.1); ok('and works once it is free',not g.is_frozen(p) and g.sun==s+50)
    b=g.graves[2,6]; ok('a frozen zombie does not move, and blocks its tile',b.health==600 and not g.zombies and not g.is_free(2,6)); lawn.put(2,2,'peashooter'); lawn.run(60); z=g.zombies
    ok('plants shoot at it until it comes out',(2,6) not in g.graves and len(z)==1 and z[0].name=='conehead' and z[0].summoned)
    g=Lawn('frostbite_caves',elements={'frozen_blocks':[['conehead',2,6]]}).game; g.warm(2,5,1,1,1); ok('heat melts it too',g.graves[2,6].health==400)
    g.zombies.clear(); g.spawns=[]; g.next_spawn=0; g.tick(); ok('the level can be won without freeing it',g.status=='won')
