def check(ok,new):
    lawn=new(tide=0); g=lawn.game; a,b=lawn.put(2,5,'wallnut'),lawn.put(2,1,'wallnut'); z=lawn.add('fisherman'); lawn.run(9.6); ok('pulls the closest plant one tile',g.grid[2][6] is a and g.grid[2][1] is b); lawn.run(5); c7=g.grid[2][7] is a; lawn.run(5); ok('and throws it off the lawn when it is next to him',c7 and a not in g.plants and 8<z.x<=8.1)
