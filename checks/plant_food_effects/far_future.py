from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'far_future','laserbean',zombies=[(2,4),(2,8),(1,4)],run=1.1); ok(f'Laser Bean: 1800 to its whole row, and then its usual 40 {lost(zs)}',lost(zs)==[1840,1840,0])
    lawn,g,p,zs=fed(new,'far_future','citron',zombies=[(2,4),(2,5),(2,7,'gargantuar_prime'),(2,8)],run=4); ok('Citron takes everyone away until a Gargantuar stops it',g.zombies==zs[2:] and lost(zs[2:])==[2500,0])
    lawn,g,p,zs=fed(new,'far_future','infinut'); z=[lawn.add('basic',r,4) for r in range(5)]; j=lawn.add('jetpack',0,4); lawn.run(15); ok('Infi-nut makes a force field over all rows, also for flying zombies',all(2.7<q.x<=3 for q in z+[j]) and 0<g.fields[2].health<10000)
    lawn.run(30); ok('until it is broken',not g.fields and z[0].x<2.7)
    lawn,g,p,zs=fed(new,'far_future','infinut'); z=lawn.add('modern_gargantuar',0,3); s=g.zombie_types[z.name]['smash_time']; lawn.run(s*6.5); a=dict(g.fields); lawn.run(s); ok('or a Gargantuar hits it 7 times',a and not g.fields)
    lawn,g,p,zs=fed(new,'far_future','magnifyinggrass',zombies=[(2,4),(2,6),(1,4)],run=4); ok(f'Magnifying Grass: 300 a second for 3 s, to the first zombie {lost(zs)}',lost(zs)==[900,0,0])
    lawn=new('far_future'); g=lawn.game; [lawn.put(r,0,'sunflower') for r in range(5)]+[lawn.put(r,1,'sunflower') for r in range(5)]; z=lawn.add('basic',2,6); z.health,z.stunned=99999,9999; lawn.put(2,2,'magnifyinggrass'); g.plant_food=1; g.feed(2,2); lawn.run(7); ok('and 0.15 s longer for each plant that makes sun',lost([z])==[1350])
