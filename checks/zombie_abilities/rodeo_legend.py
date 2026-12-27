def check(ok,new):
    lawn=new(); g=lawn.game; wall=lawn.put(2,5,'wallnut'); z=lawn.add('rodeo_legend',x=8.0); lawn.run(1.8); ok('hits the first plant with 2000 and throws his rider',wall.max_health-wall.health in range(2000,2100) and 'bull_rider' in lawn.names()); lawn.run(6.2); ok('and charges again after 6 seconds',wall.max_health-wall.health>4000 or g.grid[2][5] is None)
    lawn=new(); g=lawn.game; wall=lawn.put(2,5,'tallnut'); z=lawn.add('rodeo_legend',x=6.1); lawn.run(.2); ok('a Tall-nut does not mind the blow',wall.max_health-wall.health<50 and z.pace is None)
