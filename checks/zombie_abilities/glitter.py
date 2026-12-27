def check(ok,new):
    lawn=new(jam='pop'); g=lawn.game; z=lawn.add('glitter',x=5.0); y,far=lawn.add('basic',x=6.5),lawn.add('basic',x=8.9); g.stun(z,0); lawn.run(.3); g.damage(y,100); g.stun(y,5); g.damage(far,100); ok('nothing hurts the zombies up to three tiles behind her',y.health==190 and not y.stunned and far.health==90)
    lawn.put(2,4,'tallnut'); lawn.run(1); ok('she skates over plants',g.grid[2][4] is None)
    lawn=new(jam='metal'); g=lawn.game; z=lawn.add('glitter',x=4.9); y=lawn.add('basic',x=6.5); a=lawn.put(2,4,'tallnut'); lawn.run(1); g.damage(y,100); ok('only while pop plays',y.health==90 and g.grid[2][4] is a)
