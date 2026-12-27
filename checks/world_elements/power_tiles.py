def check(ok,Lawn,levels):
    lawn=Lawn('far_future',elements={'power_tiles':[['cross',0,0],['cross',2,2],['cross',4,1],['plus',3,3]]}); g=lawn.game
    lawn.put(0,0,'sunflower'); lawn.put(2,2,'sunflower'); lawn.put(4,1,'cherrybomb'); lawn.put(3,3,'sunflower'); lawn.put(1,1,'sunflower'); g.plant_food=2; g.feed(0,0)
    ok('one plant food for all plants on the same symbol',g.sun==9999+300 and g.plant_food==1); g.feed(1,1); ok('but not from an ordinary tile',g.sun==9999+450)
    made=[l['power_tiles'] for l in levels['far_future'] if 'power_tiles' in l]; ok('2 to 4 tiles of each symbol',all(2<=[t[0] for t in m].count(s)<=4 for m in made for s in {t[0] for t in m}) and all(len({tuple(t[1:]) for t in m})==len(m) for m in made))
