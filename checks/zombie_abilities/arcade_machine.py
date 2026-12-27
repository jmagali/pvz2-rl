def check(ok,new):
    lawn=new(jam='eight_bit'); g=lawn.game; z=lawn.add('arcade',x=7.0); machine=z.load[0]; g.stun(z,99); lawn.run(6.1); ok('8-Bit Zombies come out during their music',sum(n.startswith('eight_bit') for n in lawn.names())==1); g.damage(z,490); lawn.run(6); ok('also without the one who pushed it',machine in g.zombies and sum(n.startswith('eight_bit') for n in lawn.names())==2)
    g.level['jams'][0]['jam']='pop'; lawn.run(12); ok('but not during other music',sum(n.startswith('eight_bit') for n in lawn.names())==2)
