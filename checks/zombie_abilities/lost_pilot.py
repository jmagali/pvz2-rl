def check(ok,new):
    lawns=[new(seed=s) for s in range(40)]; pilots=[l.add('lost_pilot') for l in lawns]; ok('comes down from the fourth to the eighth column, in any row',{int(z.x) for z in pilots}=={3,4,5,6,7} and {z.row for z in pilots}=={0,1,2,3,4})
    lawn,z=lawns[0],pilots[0]; plant=lawn.put(z.row,int(z.x),'wallnut'); lawn.run(6); a=plant.health; lawn.run(2); ok('hangs there for a while, and then eats',a==plant.max_health and plant.health<a)
