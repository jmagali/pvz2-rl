def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('sunday_edition',x=8.0); lawn.run(1); slow=8-z.x; g.damage(z,1800); g.tick(); x=z.x; lawn.run(1); ok('four times as fast without the newspaper',abs((x-z.x)/slow-4)<.01)
    wall=lawn.put(2,int(z.x),'tallnut'); z.x=int(z.x)+.5; lawn.run(1); ok('and bites 5 times as hard',abs(wall.max_health-wall.health-1500)<1)
