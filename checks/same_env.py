# Plays the same random games with two versions of the code and saves everything the AI sees: same_env.py <code folder> <output file>
import sys; sys.path.insert(0,sys.argv[1])
import hashlib,numpy as np
from simulation.environment import training_environemnt
h=hashlib.sha256(); n=0
for s in range(30):
    e=training_environemnt(level='random'); o=e.reset(seed=s)[0]; r=np.random.default_rng(s)
    while True:
        for k in sorted(o): h.update(o[k].tobytes())
        m=e.action_masks(); h.update(m.tobytes())
        o,w,t,u,i=e.step(int(r.choice(np.flatnonzero(m))) if not m[0] or r.random()<.3 else 0); h.update(np.float64(w).tobytes()); n+=1
        if t or u: break
open(sys.argv[2],'w').write(h.hexdigest()+' '+str(n))
