"""What plant food does: how it is found and used, and its effect on each plant. The effects have a file for each world in
checks/plant_food_effects."""
import sys; sys.path[:0]=['.','checks']
import importlib.util
from pathlib import Path
import numpy as np, pygame
from simulation.game import *
from simulation.levels import random_level
from simulation.pieces import MAX_PLANT_FOOD
from simulation.environment import training_environemnt
from learning.model import to_layers
from display import renderer
from display.window import Window
from zombies import Lawn,ok

if __name__=='__main__':
    for path in sorted((Path(__file__).parent/'plant_food_effects').glob('*.py')):
        spec=importlib.util.spec_from_file_location(path.stem,path); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
        module.check(lambda name,good: ok(f'{path.stem}: {name}',good),Lawn)

    # ---- Finding it ----
    lawn=Lawn('modern_day'); g=lawn.game; z=lawn.add('basic'); z.food=True; g.damage(z,999); g.tick(); ok('a glowing zombie leaves plant food',g.plant_food==1)
    z=lawn.add('basic',x=-.2); z.food=True; lawn.run(1); ok('also when a lawn mower gets it',g.plant_food==2)
    z=lawn.add('basic'); z.food=True; g.charm(z); ok('and when it changes sides',g.plant_food==3)
    z=lawn.add('basic'); z.food=True; g.damage(z,999); g.tick(); ok('but only 3 can be kept',g.plant_food==MAX_PLANT_FOOD==3)
    types=load_attributes('zombies'); levels=[random_level(np.random.default_rng(s),types,5) for s in range(300)]
    share=sum(s.get('food',False) for l in levels for s in l['spawns'])/sum(len(l['waves']) for l in levels); ok(f'as often as in the real game: {share:.3f} of the waves',abs(share-.277)<.02)

    # ---- Using it ----
    lawn=Lawn('modern_day'); g=lawn.game; p=lawn.put(2,2,'peashooter'); ok('nothing happens without any',not g.feed(2,2)); g.plant_food=3
    lawn.put(0,0,'gravebuster'); ok('not on an empty tile, and not on plants without an effect',not g.feed(1,1) and not g.feed(0,0) and g.plant_food==3)
    p.health=10; ok('it uses one and heals the plant',g.feed(2,2) and g.plant_food==2 and p.health==300 and p.fed); ok('not twice at the same time',not g.feed(2,2))
    z=lawn.add('modern_gargantuar',x=2.9); lawn.run(1.9); ok('nothing hurts the plant while it lasts',g.grid[2][2] is p and p.health==300); lawn.run(5); ok('after that it can be smashed again',g.grid[2][2] is None and not p.fed)
    w=lawn.put(1,2,'wallnut'); g.plant_food=2; g.feed(1,2); z=lawn.add('basic',1,2.9); lawn.run(3); ok('armor takes the bites first',7600<w.armor<7800 and w.health==w.max_health); g.pound(w,1500); ok('and one blow',w.armor==0 and g.grid[1][2] is w); g.pound(w,1500); ok('but not two',g.grid[1][2] is None)
    from simulation.pieces import Ice; g.ice.clear(); q=lawn.put(4,2,'peashooter'); g.ice[4,2]=Ice(4,2); g.plant_food=1; ok('a plant in ice cannot be fed',not g.can_feed(4,2)); del g.ice[4,2]; ok('until it is free',g.can_feed(4,2))

    # ---- What the AI does and sees ----
    e=training_environemnt(level='modern_day'); e.reset(seed=3); g=e.game
    while g.status==CHOOSING: e.step(int(np.flatnonzero(e.action_masks())[0]))
    peashooter=g.plant_names.index('peashooter'); g.put(2,3,peashooter); action=1+(2*9+3)*e.choices+e.choices-2
    ok('it cannot use what it does not have',not e.action_masks()[action]); g.plant_food=2; masks=e.action_masks(); ok('it can feed the only plant',masks[action] and masks[1:e.first_choose_action].reshape(45,-1)[:,-2].sum()==1)
    o,*_=e.step(action); ok('and then does',g.plant_food==1 and abs(o['plant_food'][0]-1/3)<1e-6 and o['plant_boost_grid'][2,3]==1 and len(g.projectiles)>5)
    z=g.add_zombie('basic',1,6.5); z.food=True; ok('it sees who glows',e.get_observations()['zombie_food_grid'][1,6]==1); g.add_field(5,10000,7); o=e.get_observations(); ok('and force fields',(o['plant_boost_grid'][:,5]==1).all()); ok('the network gets all of it',np.isfinite(to_layers(o)).all())

    # ---- What a person does ----
    w=Window(e); c=w.controls; c.playing=True; w.new_game(); g=e.game; g.choose(0); g.start(); g.put(1,1,0)
    click=lambda place: c.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN,button=1,pos=place),w.screen,g,w.size)
    box=renderer.food_box(g,w.size); lawn_place=(renderer.LAWN_LEFT+int(1.5*w.size),int(1.5*w.size))
    click(box.center); ok('an empty counter cannot be picked up',c.selected is None); g.plant_food=2; click(box.center); a=c.selected; w.play_step(0); click(lawn_place); ok('click the counter and then a plant',a==renderer.FOOD and c.selected is None and g.plant_food==1 and g.grid[1][1].fed)
    c.handle(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_f,unicode='f'),w.screen,g,w.size); ok('F picks it up too',c.selected==renderer.FOOD); ok('the counter is inside the window',w.screen.get_rect().contains(box))

    # Every plant, with everything it does drawn, among all kinds of zombies
    size,bad=60,[]
    screen=pygame.Surface(renderer.window_size(5,9,size))
    for name in load_attributes('plants'):
        lawn=Lawn('big_wave_beach' if name in ('lilypad','tanglekelp') else 'far_future',tide=5); g=lawn.game; p=lawn.put(2,4,name); r=np.random.default_rng(1); g.plant_food=1
        for i in range(12): lawn.add(('basic','buckethead','jetpack','gargantuar_prime')[i%4],int(r.integers(5)),float(r.uniform(2,8.9)))
        if g.feed(2,4)!=bool(g.plant_types[p.type]['plant_food'] is not None): bad.append(name)
        if not g.meals and not g.effects: continue
        for _ in range(40):
            lawn.run(.5); renderer.draw_pieces(screen,g,size,.5)
        if g.meals or p.fed: bad.append(name+' never ends')
    ok(f'every effect ends and can be drawn {bad}',not bad)
