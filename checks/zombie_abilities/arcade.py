def check(ok,new):
    lawn=new(jam='punk'); g=lawn.game; z=lawn.add('arcade',x=5.0); lawn.put(2,4,'wallnut'); lawn.run(3); ok('crushes plants with the machine',g.grid[2][4] is None and lawn.names()==['arcade','arcade_machine'])
