def check(ok,make,play):
    level={'endangered':[['sunflower',1,3],['sunflower',3,4]]}; lawn=make(level); g=lawn.game
    ok('they stand there from the start',[p.type for p in g.endangered]==[g.plant_names.index('sunflower')]*2 and g.grid[1][3] is g.endangered[0])
    ok('nobody can dig them up',not g.remove(1,3)); lawn.run(5); ok('they do no harm by themselves',g.status=='playing')
    g.grid[2][4]=None; lawn.add('basic',1,3.3); lawn.run(6); ok('losing one loses the level',g.status=='lost')
    lawn=make({'endangered':[['puffshroom',1,3]]}); lawn.run(80); ok('Puff-shrooms do not go away by themselves',lawn.game.status=='playing')
    lawn=make(level); lawn.game.crush(lawn.game.endangered[1]); lawn.run(.1); ok('smashing one too',lawn.game.status=='lost')
    ok('real plants, never on the same tile',all(len({(r,c) for _,r,c in l['endangered']})==len(l['endangered']) for l in play['endangered']))
