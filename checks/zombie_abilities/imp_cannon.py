def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('imp_cannon'); lawn.run(30); ok('stays in the last column',8<z.x<=8.1); imps=[i for i in g.zombies if i.name=='imp_pirate']; ok('and shoots an imp every 10 seconds',len(imps)==2 and all(i.row==2 for i in imps))
    g.stun(z,20,butter=True); lawn.run(19); n=z.stage; ok('butter stops it',n==2)
    lawn=new(); g=lawn.game; z=lawn.add('imp_cannon',x=8.0); z.stage=5; g.zombies[:]=[z]; lawn.run(10.2); ok('in the end it explodes into six',z not in g.zombies and lawn.names()==['imp_pirate']*6)
