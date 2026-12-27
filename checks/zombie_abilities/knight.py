def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,0,'magnetshroom'); z=lawn.add('knight',x=2.0); lawn.run(.2); ok('Magnet-shroom takes his helmet',z.name=='basic' and z.health==190)
