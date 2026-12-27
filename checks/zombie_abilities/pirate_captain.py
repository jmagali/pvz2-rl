def check(ok,new):
    lawn=new(); g=lawn.game; plant=lawn.put(4,1,'sunflower'); z=lawn.add('pirate_captain',x=8.5); lawn.run(2.4); a=lawn.names(); lawn.run(.3); ok('sends his parrot after 2.5 seconds',a==['pirate_captain'] and 'parrot' in lawn.names())
    lawn.run(4); a=g.grid[4][1]; lawn.run(3.5); ok('it carries the plant away after 5 seconds and comes back',a is plant and g.grid[4][1] is None and z.gear==300 and lawn.names()==['pirate_captain'])
    lawn=new(); g=lawn.game; lawn.put(4,1,'peashooter'); z=lawn.add('pirate_captain',x=8.5); g.stun(z,5); lawn.run(4); ok('not while he is stunned','parrot' not in lawn.names())
