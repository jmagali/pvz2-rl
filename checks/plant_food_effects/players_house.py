from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'modern_day','peashooter',zombies=[(2,5)],run=8); ok(f'Peashooter shoots 60 peas and goes on as usual {lost(zs)}',1200<=lost(zs)[0]<=1300)
    lawn,g,p,zs=fed(new,'modern_day','sunflower'); ok('Sunflower gives 150 sun',g.sun==9999+150)
    lawn,g,p,zs=fed(new,'modern_day','wallnut'); ok('Wall-nut gets 8000 armor',p.armor==8000)
    lawn,g,p,zs=fed(new,'modern_day','potatomine'); mines=[q for q in g.plants if q.type==p.type]; ok('Potato Mine and two copies are armed',len(mines)==3 and not any(g.is_asleep(m) for m in mines))
    lawn,g,p,zs=fed(new,'modern_day','cabbagepult',zombies=[(0,8),(4,1),(2,5)],run=.9); ok(f'Cabbage-pult hits every zombie once {lost(zs)}',lost(zs)==[200]*3)
