def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('bully',x=5.0); g.push_back(z,2); ok('can not be pushed back',z.x==5)
