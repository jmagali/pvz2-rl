"""Whole games with random moves in every world, with all their special things."""
import sys; sys.path.insert(0,'.')
import numpy as np
from simulation.environment import WAIT,training_environemnt
from simulation.pieces import CLOSED_TILES,TILES
def ok(name,good): print('ok  ' if good else 'FAIL',name)

# Whole games with random moves
r,seen,good=np.random.default_rng(0),set(),True
for seed in range(22):
    env=training_environemnt(level='random'); obs,_=env.reset(seed=seed); g=env.game
    while True:
        m=np.flatnonzero(env.action_masks()); a=int(r.choice(m)) if m[0] or r.random()<.5 else WAIT; g.sun=max(g.sun,200)
        obs,_,end,cut,_=env.step(a)
        seen|={t.kind for t in g.tiles.values()}
        good&=all(0<=v.min() and v.max()<=1 for v in obs.values() if v.size)
        good&=all(g.grid[p.row][p.col] is p for p in g.plants) and all(g.grid[row][col] is None for (row,col),t in g.tiles.items() if t.kind in CLOSED_TILES)
        if end or cut: break
ok(f'random games in all worlds work, with {len(seen)} of {len(TILES)} kinds of tiles',good)
