def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('zombie_bull',x=8.0); lawn.run(1); a=8-z.x; lawn.put(2,6,'wallnut'); lawn.run(4); rider=next(r for r in g.zombies if r.name=='bull_rider'); ok('throws his rider over the plant',a>.35 and rider.x<3.2); g.grid[2][6]=None; x=z.x; lawn.run(1); ok('and is slow after that',x-z.x<.16)
    lawn=new(); g=lawn.game; lawn.put(2,5,'tallnut'); lawn.put(2,6,'wallnut'); z=lawn.add('zombie_bull',x=7.1); lawn.run(1.8); rider=next(r for r in g.zombies if r.name=='bull_rider'); ok('a Tall-nut stops the rider',5.5<rider.x<=6)
