def check(ok,make,play):
    def end(made):
        lawn=make({'produce_sun':1000}); g=lawn.game; g.auto_collect=True; g.make_sun(made,1,1); g.next_spawn=len(g.spawns); lawn.run(.1); return g.status
    ok('enough sun wins, and too little loses once the zombies are gone',end(1000)=='won' and end(950)=='lost')
    lawn=make({'produce_sun':1000}); g=lawn.game; g.auto_collect=False; g.make_sun(50,1,1); before=g.sun_made; g.collect(g.suns[0]); ok('a person has to pick it up',before==0 and g.sun_made==50)
    ok('starting sun does not count',g.sun>1000 and g.sun_made==50)
