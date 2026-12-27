def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,5,'wallnut'); z=lawn.add('balloon',x=6.1); lawn.run(4); ok('flies over plants',z.x<5); g.damage(z,650); g.tick(); lawn.put(2,int(z.x),'wallnut'); lawn.run(.5); ok('and walks once the balloon pops',z.flying is None and z.eating and z.health==250)
