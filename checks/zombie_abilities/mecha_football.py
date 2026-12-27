def check(ok,new):
    lawn=new(); g=lawn.game; a,b=lawn.put(2,1,'wallnut'),lawn.put(2,0,'sunflower'); z=lawn.add('mecha_football',x=1.9); lawn.run(1.1); ok('pushes all plants one tile, and the last one off the lawn',g.grid[2][0] is a and g.grid[2][1] is None and b not in g.plants)
    lawn=new(); g=lawn.game; a,b=lawn.put(2,5,'peashooter'),lawn.put(2,4,'spikerock'); z=lawn.add('mecha_football',x=5.9); lawn.run(1.1); ok('spikes can not be pushed, so the plant is hurt',a not in g.plants and g.grid[2][4] is b)
