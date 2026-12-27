def check(ok,new):
    lawn=new(); g=lawn.game; wall=lawn.put(2,2,'wallnut'); lawn.put(2,6,'tallnut'); z=lawn.add('prospector',x=8.2); lawn.run(5); ok('flies behind all plants',z.stage==1 and 0<=z.x<1.5); lawn.run(9); ok('and eats them from behind, on his way to the right',z.eating and wall.health<wall.max_health and g.status=='playing' and g.mowers[2] is not None)
    lawn=new(); g=lawn.game; z=lawn.add('prospector',x=8.2); g.chill(z,1); lawn.run(8); a=z.stage; ok('cold puts out his fuse',z.x<7.5 and z.stage==2); g.damage(z,1,thaws=True); lawn.run(.2); ok('fire lights it again',z.stage==1)
    lawn=new(); g=lawn.game; z=lawn.add('prospector',x=7.9); g.zombie_types['prospector']['speed']=2; lawn.run(8); ok('leaves the lawn on the right',not g.zombies)
