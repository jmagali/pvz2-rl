import numpy as np
from simulation.environment import training_environemnt
def check(ok,make,play):
    e=training_environemnt(level='last_stand'); o,_=e.reset(seed=0); g=e.game; n=g.plant_names.index
    ok('no plants that make sun or are free',not any(g.allows(n(p)) for p in ('sunflower','twinsunflower','puffshroom','iceberglettuce','sunbean','goldleaf')) and g.allows(n('peashooter')))
    while g.status=='choosing': o,*_=e.step(int(np.flatnonzero(e.action_masks())[0]))
    m=e.action_masks(); ok('then comes the planning, where the AI plants or sends for the zombies',g.status=='planning' and o['planning'][0]==1 and m[-1] and not m[0] and m[1:-1].any())
    g.chosen[0]=n('wallnut'); sun=g.sun; g.place(0,0,g.chosen[0]); again=g.place(1,0,g.chosen[0]); g.tick()
    ok('no time passes and seeds do not recharge',again and g.ticks==0 and not any(g.recharge)); g.remove(0,0); g.remove(1,0); ok('digging up gives all sun back',g.sun==sun and g.sun_spent==0)
    g.chosen[1]=n('cherrybomb'); g.sun=9999; ok('nothing that is used up at once',not g.is_ready(n('cherrybomb')))
    e.step(e.action_space.n-1); ok('sending for them starts the level',g.status=='playing' and g.ticks>0 and not e.action_masks()[-1])
    ok('no sun falls',g.level['sky_sun_amount']==0); g.place(0,0,n('wallnut')); g.remove(0,0); ok('from then on digging up gives nothing',g.sun==9999-g.plant_types[n('wallnut')]['sun_cost'])
