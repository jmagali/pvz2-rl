import numpy as np
from simulation.levels import random_level
from simulation.attributes import load_attributes

def check(ok,new):
    lawn=new(); g=lawn.game; camels=[lawn.add('camel') for _ in range(4)]; gaps=[round(b.x-a.x,3) for a,b in zip(camels,camels[1:])]; ok('they line up behind each other',gaps==[.8]*3)
    ok('and together they show one camel',[g.zombie_types['camel']['look'](g,z) for z in camels]==[0,1,1,2])
    g.stun(camels[1],2); lawn.run(1); xs=[z.x for z in camels]; lawn.run(.5); ok('a stun holds all of them',[z.x for z in camels]==xs)
    lawn=new(); camels=[lawn.add('camel') for _ in range(3)]; lawn.put(2,8,'wallnut'); lawn.run(2); xs=[z.x for z in camels]; lawn.run(2); ok('when the first one eats, the others wait',camels[0].eating and [z.x for z in camels]==xs)
    types=load_attributes('zombies'); groups=[[s for s in random_level(np.random.default_rng(i),types,world='ancient_egypt')['spawns'] if s['zombie']=='camel'] for i in range(60)]
    ok('levels send 3 to 6 of them into one row',any(groups) and all('row' in s for group in groups for s in group) and all(3<=sum((s['time'],s['row'])==(t['time'],t['row']) for t in group) for group in groups for s in group))
    lawn=new(); z=lawn.add('camel',2,5); lawn.run(.1); z.health=-5; lawn.game.chill(z,5); ok('a shot that kills and chills one does no harm',z.health<=0)
