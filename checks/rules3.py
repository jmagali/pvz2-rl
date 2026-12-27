exec(open(__file__.replace('rules3','rules2')).read().split('hits=butter')[0])
from simulation.game import *; from simulation.environment import *
from simulation import challenges; challenges.SPECIAL_LEVELS=0 # Only normal levels
zs=[B(2,5),B(2,5.9),B(1,4.2),B(3,6.4),B(2,7.6),B(0,5)]; g=G(*zs); p=put(g,2,1,'coconutcannon'); run(g,2); ok('waits for a click',not g.projectiles and all(z.health==1290 for z in zs))
x=[z.x for z in zs]; ok('fires once',g.fire(2,1) and not g.fire(2,1)); run(g,1.5); d=[1290-z.health for z in zs]; ok(f'900 to the first, 300 around it, nothing further away {d}',d==[900,300,300,300,0,0])
run(g,13.3); a=g.fire(2,1); run(g,.3); 
if g.grid[2][1]: ok('reloads in 15 s',not a and g.fire(2,1))
g=G(B(0,8)); put(g,0,0,'peashooter'); ok('other plants cannot be fired',not g.fire(0,0) and not g.fire(1,1)); put(g,3,0,'coconutcannon'); g.fire(3,0); run(g,4); ok('a miss leaves the lawn',not [q for q in g.projectiles if q.row==3])
e=training_environemnt(level='random'); seen=set(); allowed=set(); r=np.random.default_rng(0)
for s in range(300):
    e.reset(seed=s)
    while e.game.status==CHOOSING: e.step(int(r.choice(np.flatnonzero(e.action_masks()))))
    seen|=set(e.game.chosen); allowed|={i for i in N.values() if e.game.allows(i)}; assert len(e.game.chosen)==7
ok('the AI brings every plant but the cannon',seen==allowed-{i for n,i in N.items() if load_attributes('plants')[n].get('manual')} and N['gravebuster'] in seen)
e.reset(); e.step(e.first_choose_action+N['coconutcannon']); ok('not even by a forbidden move',e.game.chosen==[])
