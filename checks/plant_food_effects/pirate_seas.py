from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'pirate_seas','kernelpult',zombies=[(0,8),(4,1)]); [setattr(z,'stunned',0) for z in zs]; lawn.run(.9); ok('Kernel-pult: butter for everyone, for 8 s',lost(zs)==[40,40] and all(z.buttered and 78<=z.stunned<=80 for z in zs))
    lawn,g,p,zs=fed(new,'pirate_seas','snapdragon',zombies=[(1,3.1),(3,5.4),(2,6.1),(2,1)],run=1.1); ok(f'Snapdragon: 1800 in the 3 x 3 tiles in front {lost(zs)}',1800<=lost(zs)[0]<1900 and lost(zs)[1:]==[1800,0,0])
    for name,damage in (('spikeweed',720),('spikerock',1440)):
        lawn,g,p,zs=fed(new,'pirate_seas',name,zombies=[(2,7),(2,.5),(1,4)]); barrel=lawn.add('barrel',2,6); lawn.run(4.5); ok(f'{name}: {damage} in its row, pulls everyone in and breaks barrels {lost(zs)}',lost(zs)[2]==0 and all(abs(x-damage)<=1 for x in lost(zs)[:2]) and all(abs(z.x-2.2)<.01 for z in zs[:2]) and barrel not in g.zombies)
    lawn,g,p,zs=fed(new,'pirate_seas','springbean',zombies=[(0,3),(4,8.5)]); ok('Spring Bean bounces everyone back 1.25 tiles',[z.x for z in zs]==[4.25,9])
    lawn,g,p,zs=fed(new,'pirate_seas','threepeater',zombies=[(2,5),(1,2.4),(3,3.4)],run=8); ok(f'Threepeater shoots ahead and turns up and down {lost(zs)}',lost(zs)[0]>=600 and all(lost(zs)))
    lawn,g,p,zs=fed(new,'pirate_seas','coconutcannon',zombies=[(2,4),(2,6),(1,8.5)],run=3); ok(f'Coconut Cannon takes its row along and explodes at the edge {lost(zs)}',lost(zs)==[1200]*3 and zs[0].x>8.5)
