def check(ok,new):
    lawn=new(); g=lawn.game; plant=lawn.put(2,8,'wallnut'); z=lawn.add('zombie_king'); lawn.run(6); ok('crushes the plant in the last column and stays there',g.grid[2][8] is None and 8<z.x<=8.1)
    y=lawn.add('conehead',row=1,x=7.8); f=lawn.add('basic',row=2,x=1.5); g.stun(f,99); y.health=100; lawn.run(3); ok('makes a knight out of a peasant close to him',y.name=='knight' and y.health==1700 and f.name=='basic')
    g.zombies=[z]; g.next_spawn=1; g.tick(); ok('gives up when he is the last one',g.status=='won')
