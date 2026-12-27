from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'far_future','laserbean',zombies=[(2,4),(2,8),(1,4)],run=1.1); ok(f'Laser Bean: 1800 to its whole row, and then its usual 40 {lost(zs)}',lost(zs)==[1840,1840,0])
    lawn,g,p,zs=fed(new,'far_future','citron',zombies=[(2,4),(2,5),(2,7,'gargantuar_prime'),(2,8)],run=4); ok('Citron takes everyone away until a Gargantuar stops it',g.zombies==zs[2:] and lost(zs[2:])==[2500,0])
    lawn,g,p,zs=fed(new,'far_future','infinut'); z=[lawn.add('basic',r,4) for r in range(5)]; j=lawn.add('jetpack',0,4); lawn.run(15); ok('Infi-nut makes a force field over all rows, also for flying zombies',all(2.7<q.x<=3 for q in z+[j]) and 0<g.fields[2].health<10000)
    lawn.run(30); ok('until it is broken',not g.fields and z[0].x<2.7)
    lawn,g,p,zs=fed(new,'far_future','infinut'); z=lawn.add('modern_gargantuar',0,3); s=g.zombie_types[z.name]['smash_time']; lawn.run(s*6.5); a=dict(g.fields); lawn.run(s); ok('or a Gargantuar hits it 7 times',a and not g.fields)
