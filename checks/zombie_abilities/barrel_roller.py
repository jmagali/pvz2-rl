def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('barrel_roller',x=5.0); barrel=z.load[0]; lawn.put(2,4,'wallnut'); lawn.run(3); ok('crushes plants',g.grid[2][4] is None and barrel.x<z.x)
    pea=lawn.put(2,0,'peashooter'); lawn.run(3); ok('the barrel stops peas',z.health==190 and barrel.health<1100)
    lawn=new(); g=lawn.game; z=lawn.add('barrel_roller',x=5.0); lawn.put(2,0,'cabbagepult'); lawn.run(4); ok('lobbed shots fly over it',z.health<190)
    lawn=new(); g=lawn.game; z=lawn.add('barrel_roller',x=5.0); spike=lawn.put(2,4,'spikeweed'); lawn.run(1); ok('Spikeweed breaks the barrel, and is used up',not z.load or z.load[0].health<=0 and g.grid[2][4] is None)
    lawn=new(); g=lawn.game; z=lawn.add('barrel_roller',x=5.0); spike=lawn.put(2,4,'spikerock'); lawn.run(1); ok('Spikerock can break three',g.grid[2][4] is spike and round(spike.health/spike.max_health,2)==.67)
