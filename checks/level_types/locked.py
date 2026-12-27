import numpy as np
from simulation.environment import training_environemnt
def check(ok,make,play):
    e=training_environemnt(level='big_wave_beach'); e.reset(seed=1); seen=set()
    for seed in range(40):
        e=training_environemnt(level='locked'); e.reset(seed=seed); g=e.game; given=list(g.fixed); choice=g.level['locked']['choice']; seen.add(choice>0)
        if g.level['world'] in ('ancient_egypt','big_wave_beach'): assert g.slots==len(given)+choice
        if not choice: assert g.status=='playing' and g.chosen==given
        else:
            assert g.status=='choosing' and not g.choose(given[0]) and given[0] in g.chosen
            while g.status=='choosing': e.step(int(np.flatnonzero(e.action_masks())[0]))
            assert len(g.chosen)==g.slots and g.chosen[:len(given)]==given
    ok('the given plants stay, and only the other slots are chosen',seen=={True,False})
