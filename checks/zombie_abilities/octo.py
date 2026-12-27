def check(ok,new):
    lawn=new(tide=0); g=lawn.game; far,near=lawn.put(2,1,'peashooter'),lawn.put(2,4,'peashooter'); z=lawn.add('octo'); lawn.run(9.1); ok('binds the closest plant in his row',(2,4) in g.ice and g.ice[2,4].kind=='octopus' and g.ice[2,4].health<=400 and g.is_frozen(near) and not g.is_frozen(far))
    g.warm(2,4,1,1,1,explosion=True); ok('heat does nothing to an octopus',(2,4) in g.ice); g.damage_obstacle(g.ice[2,4],400); ok('damage frees the plant',not g.is_frozen(near))
