def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('tent',x=5.2); lawn.run(20.1); ok('one zombie comes out every 10 seconds',len(g.zombies)==3 and set(lawn.names())<={'tent','basic','conehead','buckethead'}); g.damage(z,700); g.tick(); ok('until it is destroyed',z not in g.zombies)
