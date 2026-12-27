def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,4,'tallnut'); z=lawn.add('rockpuncher',x=4.9); lawn.run(.2); ok('smashes a plant at once, and burns the ground',g.grid[2][4] is None and g.has_patch('scorched',2,4) and not g.is_free(2,4)); g.zombies=[]; lawn.run(25.1); ok('for 25 seconds',g.is_free(2,4))
    nut=lawn.put(2,4,'primalwallnut'); z=lawn.add('rockpuncher',x=4.9); lawn.run(2); a=g.grid[2][4]; lawn.run(1.5); ok('Primal Wall-nut lasts for two punches, and protects the ground',a is nut and g.grid[2][4] is None and not g.has_patch('scorched',2,4))
