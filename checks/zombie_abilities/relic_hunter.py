def check(ok,new):
    lands=set()
    for seed in range(20): lawn=new(seed=seed); lawn.put(2,7,'wallnut'); z=lawn.add('relic_hunter'); lawn.run(2.05); lands.add(int(z.x+.1))
    ok(f'lands in the fourth, fifth or sixth column',lands=={3,4,5})
