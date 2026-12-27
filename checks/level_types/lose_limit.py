def check(ok,make,play):
    lawn=make({'lose_limit':1}); g=lawn.game; p=[lawn.put(r,3,'sunflower') for r in range(4)]
    g.remove(0,3); g.lose(p[1]); lawn.run(.1); ok('digging up and using up do not count',g.plants_lost==0)
    z=lawn.add('basic',2,3.3); lawn.run(6); ok('eaten ones do, and one is allowed',g.plants_lost==1 and g.status=='playing')
    g.crush(p[3]); lawn.run(.1); ok('one too many loses the level',g.status=='lost')
