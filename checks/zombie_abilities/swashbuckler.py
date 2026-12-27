def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,6,'wallnut'); z=lawn.add('swashbuckler'); lawn.run(1); ok('nothing can hit him while he swings',z.flight and z not in g.in_row[2]); lawn.run(1.1); ok('lands in the fourth column',z.flight is None and 3<z.x<=3.2)
    lawn=new(); lawn.put(2,6,'tallnut'); z=lawn.add('swashbuckler'); lawn.run(2.1); ok('a Tall-nut is in the way',6.9<z.x<=7)
