def check(ok,new):
    lawn=new(); z=lawn.add('ra',x=8.0); g=lawn.game; g.sun=100
    g.ticks+=1; g.new_suns=[]; g._sort_zombies(); g.make_sun(50,1.5,1.4); g._update_zombies(); ok('takes a sun that was just made',g.sun==100 and z.gear==50)
    x=z.x; g.tick(); ok('and stands still while he does',z.x==x)
    z.gear=250; z.timer=0; g.make_sun(50,1.5,1.4); g._update_zombies(); ok('but never more than 250',z.gear==250 and g.sun==150)
    g.damage(z,190); g._remove_zombies(); ok('all of it comes back when he dies',g.sun==400)
    lawn=new(); g=lawn.game; g.auto_collect=False; z=lawn.add('ra',x=8.0); g.make_sun(50,1.5,1.4); lawn.run(2); early=len(g.suns); lawn.run(2); ok('a person has a moment to pick it up first',early==1 and not g.suns and z.gear==50)
