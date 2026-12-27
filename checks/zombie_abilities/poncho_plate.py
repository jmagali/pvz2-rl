def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('poncho_plate',x=2.0); look=g.zombie_types['poncho_plate']['look']; a=look(g,z); g.damage(z,60); ok('the poncho hides the grate at first',(a,look(g,z))==(0,1))
    lawn.put(2,0,'magnetshroom'); lawn.run(.2); ok('Magnet-shroom takes the grate',z.name in ('poncho','basic') and z.health<=250)
