def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,5,'wallnut'); z=lawn.add('bug_buckethead',x=6.1); lawn.run(4); ok('flies over plants',z.x<5); g.damage(z,350); g.tick(); ok('and drops its zombie when it dies',lawn.names()==['buckethead'])
    z=lawn.add('bug_buckethead',row=1); g.stun(z,1,butter=True); g.tick(); ok('butter kills the bug',z not in g.zombies)
