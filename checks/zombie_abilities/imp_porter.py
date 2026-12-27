def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('imp_porter',x=6.5); lawn.run(8); ok('walks on without a gold tile',lawn.names()==['imp_porter'] and z.stage==0)
    lawn=new(); g=lawn.game; g.cover('gold',2,7,g.plant_names.index('goldleaf')); z=lawn.add('imp_porter',x=8.1); lawn.run(4); ok('becomes a tent on a gold tile',lawn.names()==['tent'])
    lawn=new(); g=lawn.game; plant=lawn.put(2,7,'wallnut'); z=lawn.add('imp_porter',x=7.5); g.damage(z,350); g.tick(); ok('if he dies first, his backpack crushes the plant there',lawn.names()==['backpack'] and plant not in g.plants)
