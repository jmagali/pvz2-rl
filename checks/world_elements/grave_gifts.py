from simulation.pieces import Grave
def check(ok,Lawn,levels):
    lawn=Lawn('dark_ages',elements={'grave_gifts':{'sun':1}}); g=lawn.game; g.add_graves(3); ok('new graves get one',all(x.gift=='sun' for x in g.graves.values()))
    a=next(iter(g.graves.values())); g.damage_obstacle(a,699); s=g.sun; g.damage_obstacle(a,1); ok('a destroyed one leaves 100 sun',g.sun==s+100 and len(g.graves)==2)
    g.graves={(2,5):Grave(2,5,gift='food')}; lawn.put(2,5,'gravebuster'); lawn.run(5); ok('Grave Buster gets the plant food too',g.plant_food==1 and not g.graves)
    ok('graves in Ancient Egypt are empty',not any('grave_gifts' in l for l in levels['ancient_egypt']))
