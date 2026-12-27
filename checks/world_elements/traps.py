def check(ok,Lawn,levels):
    lawn=Lawn('lost_city',elements={'traps':[['flame',2,5],['boulder',0,6]]}); g=lawn.game; p,q=lawn.put(2,1,'wallnut'),lawn.put(3,1,'wallnut'); far,fly,other=lawn.add('basic',2,8.5),lawn.add('bug',2,8.5),lawn.add('basic',3,8.5); lawn.add('basic',2,6.05)
    lawn.run(1); ok('fire takes the row, plants too, but not what flies',p not in g.plants and q in g.plants and far not in g.zombies and fly in g.zombies and other in g.zombies)
    z=lawn.add('basic',2,5.5); lawn.run(1); ok('then it needs a while',z in g.zombies); lawn.run(15); z=lawn.add('basic',2,5.5); lawn.run(.3); ok('until it works again',z not in g.zombies)
    g.zombies.clear(); near=lawn.put(4,5,'wallnut'); big=lawn.add('porter_gargantuar',3,6.2); big.stunned=99; last=lawn.add('basic',4,8.5); last.stunned=99; g.recharge=[0]*len(g.recharge); g.sun=999; g.place(0,6,g.plant_names.index('puffshroom')); lawn.run(1.5)
    ok('planting on it rolls a boulder down two columns, also over a Gargantuar',big not in g.zombies and near not in g.plants and last in g.zombies and not g.grid[0][6])
    made=[l['traps'] for l in levels['lost_city'] if 'traps' in l]; ok('five in a level, of both kinds',made and all(len(m)==5 and len({t[0] for t in m})==2 for m in made))
