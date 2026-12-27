def check(ok,new):
    lawn=new(); g=lawn.game; plant=lawn.put(4,1,'peashooter'); z=lawn.add('pirate_captain',x=8.5); lawn.run(5); p=next(p for p in g.zombies if p.name=='parrot'); ok('sits on its plant, where it can be hit',(p.row,int(p.x))==(4,1) and p in g.in_row[4])
    g.damage(p,300); lawn.run(10); ok('dead, it lets go for good',g.grid[4][1] is plant and lawn.names()==['pirate_captain'])
