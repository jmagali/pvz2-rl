def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,4,'tallnut'); z=lawn.add('pianist',x=5.0); lawn.run(3); ok('rolls over any plant',g.grid[2][4] is None and z.x<4.9)
    a,b=lawn.add('conehead',row=0),lawn.add('poncho',row=0) or lawn.add('flag',row=0); g.stun(b,1); lawn.run(5.1); ok('cowboys change rows',a.row==1 and b.row==0)
    lawn=new(); g=lawn.game; lawn.put(2,4,'spikeweed'); z=lawn.add('pianist',x=5.0); lawn.run(1); ok('spikes stop him',z not in g.zombies)
