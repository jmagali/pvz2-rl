from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'neon_mixtape_tour','phatbeet',zombies=[(1,3),(0,4),(2,6)],run=1.1); ok(f'Phat Beet: 400 close by with its next beat and 200 further away {lost(zs)}',lost(zs)==[415,200,0])
    lawn,g,p,zs=fed(new,'neon_mixtape_tour','celerystalker'); ok('Celery Stalker makes 3 copies',sum(q.type==p.type for q in g.plants)==4)
    lawn,g,p,zs=fed(new,'neon_mixtape_tour','garlic',zombies=[(2,4),(2,8),(0,4)]); ok('Garlic sends its row away',[z.row in (1,3) for z in zs]==[True,True,False])
    lawn,g,p,zs=fed(new,'neon_mixtape_tour','sporeshroom',zombies=[(0,5)]); a=lawn.add('basic',4,6.1); a.stunned=999; lawn.put(2,2,'sporeshroom'); g.plant_food=1; g.feed(2,2); lawn.run(1.7); ok('Spore-shroom grows where it kills',a not in g.zombies and g.grid[4][6] and g.grid[4][6].type==p.type)
