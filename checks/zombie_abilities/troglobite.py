def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('troglobite',x=5.0); ok('pushes three blocks',[b.name for b in z.load]==['ice_block']*3 and z.load[0].x<z.load[1].x<z.load[2].x<z.x); lawn.put(2,4,'wallnut'); lawn.run(3); ok('which crush plants',g.grid[2][4] is None)
