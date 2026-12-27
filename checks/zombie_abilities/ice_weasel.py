def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('ice_weasel',x=8.0); lawn.run(1); ok('is almost as fast as a chicken',6<z.x<6.5); g.freeze(z,5); ok('can not be frozen, only chilled',not z.frozen and z.chilled)
