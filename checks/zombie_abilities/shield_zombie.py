def check(ok,new):
    lawn=new(); g=lawn.game; [lawn.put(r,0,'peashooter') for r in range(4)]; z=lawn.add('shield_zombie',x=8.5); lawn.run(3); others=[lawn.add('buckethead',row=r,x=z.x+.3) for r in range(4)]; lawn.run(6); hurt=[1290-o.health for o in others]; ok(f'the field stops shots in three rows {hurt}',hurt[1:]==[0,0,0] and hurt[0]>0 and z.health==500 and z.gear<1200)
    z.gear=10; lawn.run(3); a=z.gear; lawn.run(5); ok('it breaks, and comes back after 5 seconds',a<=0 and z.gear>0); g.stun(z,1); g.tick(); ok('a stun switches it off',z.gear==0)
    lawn=new(); g=lawn.game; z=lawn.add('shield_zombie',x=4.0); lawn.run(4); beam=lawn.put(2,1,'laserbean'); lawn.run(1); ok('lasers go through',z.health<500)
