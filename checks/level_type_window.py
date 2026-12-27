"""Clicking in special levels, and what the window says about them."""
import sys; sys.path.insert(0,'.')
import numpy as np, pygame
from display import renderer
from display.window import Window
from simulation.challenges import CHALLENGES
from simulation.environment import training_environemnt
from learning.games import record_of
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def click(w,*places):
    for p in places: pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=p,button=1))
    w.play_step(0)
def draw(w): renderer.human_renderer(w.screen,w.env.game,w.size,w.controls,{},1.,.5,(),w.message)
def window(kind): w=Window(training_environemnt(level=kind)); w.controls.playing=True; w.new_game(); return w,w.env.game

w,g=window('last_stand'); names=[g.plant_names.index(n) for n in ('peashooter','wallnut')]; cards=renderer.choice_cards(w.screen,g)
click(w,*(cards[n].center for n in names),renderer.start_button(w.screen).center); ok('the start button leads to the planning',g.status=='planning')
r,c=next((r,c) for r in range(5) for c in range(9) if g.can_place(r,c,names[0])); cell=(renderer.LAWN_LEFT+c*w.size+60,r*w.size+60); sun=g.sun
click(w,renderer.seed_packet(0).center,cell); ok('planting works while time stands still',g.sun==sun-100 and g.ticks==0); draw(w)
click(w,renderer.shovel_button(w.screen).center,cell); ok('so does the shovel, with all sun back',g.sun==sun and g.grid[r][c] is None)
click(w,renderer.zombies_button(g,w.size).center); ok('the button sends for the zombies',g.status=='playing')
w,g=window('conveyor'); ok('a belt needs no start',g.status=='playing'); plant=g.belt[1]; before=g.belt.count(plant)
r,c=next((r,c) for r in range(5) for c in range(9) if g.can_place(r,c,plant)); click(w,renderer.seed_packet(1).center,(renderer.LAWN_LEFT+c*w.size+60,r*w.size+60))
ok('planting from the belt takes it off the belt',g.belt.count(plant)==before-1 and g.sun==0); draw(w)
said,fits=set(),True
for kind in CHALLENGES:
    w,g=window(kind); draw(w); first=pygame.image.tobytes(w.screen,'RGB')
    if g.status=='choosing':
        for n in range(len(g.plant_names)): len(g.chosen)<g.slots and n not in g.chosen and g.choose(n)
        g.start()
    if g.status=='planning': g.send_zombies()
    g.tick(); w.note_waves(); said.add(w.message[0]); draw(w); fits&=renderer.message_label(w.message[0]).get_width()<9*w.size-40; ok(f'{kind} is remembered',kind in record_of(g)['special'])
    g.status='lost'; draw(w)
ok(f'every kind is announced and drawn: {len(said)}',len(said)==len(CHALLENGES) and fits)
