import sys; sys.path.insert(0,'.')
import numpy as np,torch; from simulation.game import *; from simulation.environment import *; from learning.model import *
torch.set_num_threads(1); torch.manual_seed(0); W=[];waits=[]
e=training_environemnt(level='random'); m=PlantModel(len(to_layers(e.reset()[0])),e.choices)
# By name, because plants get other numbers when new ones are added
SUNFLOWER,PEASHOOTER,REPEATER,BLOOMERANG,*OTHERS=(list(load_attributes('plants')).index(n) for n in ('sunflower','peashooter','repeater','bloomerang','wallnut','bonkchoy','iceberglettuce'))
BRING=(BLOOMERANG,REPEATER,PEASHOOTER,SUNFLOWER,*OTHERS)
def rule(e,plants,mow,seed):
    e.reset(seed=seed); g=e.game; [g.choose(i) for i in plants]; g.start()
    if not mow: g.mowers=[None]*5
    pea=[p for p in (BLOOMERANG,REPEATER,PEASHOOTER) if p in plants]
    while g.status==PLAYING and g.ticks<MAX_STEPS*TICKS_PER_STEP:
        if g.ticks%5==0:
            near=[min([z.x for z in g.zombies if z.row==r],default=99) for r in range(5)]; hp=[sum(z.health for z in g.zombies if z.row==r) for r in range(5)]
            dmg=lambda r:sum({PEASHOOTER:1,REPEATER:2,BLOOMERANG:1.5}.get(p.type,0) for p in g.grid[r] if p)
            need=sorted((r for r in range(5) if hp[r] and dmg(r)*180<hp[r]),key=lambda r:(dmg(r)>0,near[r]))
            suns=sum(p.type==SUNFLOWER for p in g.plants); done=False
            for r in need[:1]:
                for c in range(1,6):
                    if g.grid[r][c] is None and c+1<near[r] and any(g.place(r,c,p) for p in pea): done=True;break
                done=done or dmg(r)==0
            if not done and suns<8:
                for c in (0,1):
                    for r in (2,1,3,0,4):
                        if not done and g.grid[r][c] is None: done=g.place(r,c,SUNFLOWER) or done
            if not done and g.sun>=250:
                r=min(range(5),key=dmg)
                for c in range(2,6):
                    if g.grid[r][c] is None and any(g.place(r,c,p) for p in pea): break
        g.tick()
    return g.status==WON,sum(x is None for x in g.mowers)

from simulation import levels
levels.ZOMBIES=tuple(map(int,sys.argv[1:3]))
if len(sys.argv)>3: levels.NIGHT_GRAVES=levels.DAY_GRAVES=float(sys.argv[3])
R=range(2_000_000,2_000_060)
def used(g): return sum(x is None or x.moving for x in g.mowers)
x=[]
for s in R: x.append((rule(e,BRING,True,s)[0],used(e.game),len(e.game.spawns)))
x=np.array(x)
w=0
for s in R:
    o,_=e.reset(seed=s)
    while True:
        o,_,t,u,_=e.step(m.pick_action(o,e.action_masks()))
        if t or u: w+=e.game.status==WON; break
print(f'{sys.argv[1]:>3} to {sys.argv[2]:>3} zombies, graves in {levels.DAY_GRAVES:.0%} of the dry levels: simple player {x[:,0].mean():.0%} (mowers used {x[:,1].mean():.1f}), untrained model {w/len(R):.0%}, {x[:,2].mean():.0f} zombies on average',flush=True)
