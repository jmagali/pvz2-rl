def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,5,'wallnut'); lawn.put(2,4,'spikeweed'); z=lawn.add('dodo_rider',x=6.2); lawn.run(1); a=z.flying; lawn.run(14); ok('glides over walls and spikes',a=='high' and z.x<3.5 and z.health>=470 and not z.flying)
    lawn=new(); p=lawn.put(2,5,'peashooter'); p.health=p.max_health=1000; z=lawn.add('dodo_rider',x=6.2); lawn.run(3); ok('eats other plants',z.eating and p.health<1000)
    lawn=new(); g=lawn.game; w=lawn.put(2,5,'wallnut'); z=lawn.add('dodo_rider',x=5.8); lawn.run(.3); g.stun(z,1); g.tick(); ok('a stun brings it down',z.flying is None)
