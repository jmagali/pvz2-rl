def check(ok,Lawn,levels,world='ancient_egypt',name='sandstorm'):
    lawn=Lawn(world,elements={name:[]}); g=lawn.game; g.spawns=[{'time':1,'zombie':'basic','ambush':name}]; lawn.put(2,8,'wallnut'); lawn.run(1); z=g.zombies[0]
    ok('it takes a zombie to a tile in the middle',3<=z.storm<7); goal=z.storm; row=z.row; w=lawn.put(row,7,'wallnut'); lawn.run(1); ok('fast, and over plants',6.5<z.x<7.2 and w.health==w.max_health)
    h=z.health; g.damage(z,20); ok('it can be hurt on the way',z.health==h-20)
    lawn.run((z.x-goal)/2+.1); x=z.x; lawn.run(1); ok('and then it walks on',z.storm is None and abs(x-goal)<.05 and x-z.x>.15)
    sizes=[sum(s.get('ambush')==name and s['time']==a['time'] for s in l['spawns']) for l in levels[world] for a in l.get('ambushes',[]) if a['kind']==name]
    ok(f'{min(sizes)} to {max(sizes)} zombies at a time',len(sizes)>100)
