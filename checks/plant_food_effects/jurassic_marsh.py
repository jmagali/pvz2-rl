from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'jurassic_marsh','primalpeashooter',zombies=[(2,4),(2,4.2)],run=6); ok(f'Primal Peashooter pushes the whole row back {lost(zs)}',all(x>=300 for x in lost(zs)) and all(z.x>7 for z in zs))
    lawn,g,p,zs=fed(new,'jurassic_marsh','primalwallnut'); ok('Primal Wall-nut gets 8000 armor',p.armor==8000); g.pound(p,1500); ok('which a blow only dents',p.armor==6500)
    lawn,g,p,zs=fed(new,'jurassic_marsh','primalsunflower'); ok('Primal Sunflower gives 225 sun',g.sun==9999+225)
    lawn,g,p,zs=fed(new,'jurassic_marsh','primalpotatomine'); mines=[q for q in g.plants if q.type==p.type]; ok('Primal Potato Mine and two copies are armed',len(mines)==3 and not any(g.is_asleep(m) for m in mines))
