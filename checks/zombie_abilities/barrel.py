def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('barrel_roller',x=5.0); barrel=z.load[0]; g.damage(barrel,1100); lawn.run(1); imps=[i for i in g.zombies if i.name=='imp_pirate']; ok('two imps jump into the rows next to it',sorted(i.row for i in imps)==[1,3])
    lawn=new(); g=lawn.game; z=lawn.add('barrel_roller',x=5.0); barrel=z.load[0]; g.damage(z,190); lawn.run(2.5); a=barrel in g.zombies; lawn.run(1); ok('without its roller it lies still and breaks after a while',a and barrel not in g.zombies and lawn.names()==['imp_pirate']*2)
    g.freeze(barrel,5); g.poison(barrel,5,5); g.charm(barrel); ok('nothing but damage affects it',not (barrel.frozen or barrel.poisoned or barrel.charmed))
