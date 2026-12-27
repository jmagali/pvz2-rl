# A person on a level with water: choosing Lily Pad, planting it and something on it, and digging both up
import sys; sys.path.insert(0,'.')
import pygame; from display import renderer
from simulation.game import *; from simulation.environment import *; from display.window import Window
def ok(n,c): print('ok  ' if c else 'FAIL',n)
e=training_environemnt(level='random'); w=Window(e); w.controls.speed=1; N=e.game.plant_names
def click(p,b=1): pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=p,button=b)); w.play_step(0)
pygame.event.post(pygame.event.Event(pygame.KEYDOWN,key=pygame.K_p,unicode='')); w.play_step(0)
def fresh(wet):
    while bool(e.game.tide_line)!=wet: w.new_game()
    return e.game
tile=lambda g,c: (renderer.LAWN_LEFT+c*w.size+50,3*w.size+50)
card=lambda n: renderer.choice_cards(w.screen,e.game)[N.index(n)].center
g=fresh(False); ok('Lily Pad can not be chosen for a dry level',N.index('lilypad') not in renderer.choice_cards(w.screen,g))
g=fresh(True); names=['lilypad','peashooter','potatomine']+[n for n in ('tanglekelp',) if n in N]
for n in names: click(card(n))
ok('it can on a level with water',[N[i] for i in g.chosen]==names); click(renderer.start_button(w.screen).center); ok('the level starts',g.status==PLAYING)
def use(slot,c): g.sun=999; g.recharge=[0]*len(N); click(renderer.seed_packet(slot).center); click(tile(g,c)); done=w.controls.selected is None; w.controls.selected=None; return done
ok('Peashooter does not go in the water',not use(1,8)); ok('Lily Pad does',use(0,8) and g.pads[3][8] is not None); ok('but not on the lawn',not use(0,0))
ok('Peashooter goes on the Lily Pad',use(1,8) and g.grid[3][8].type==N.index('peashooter')); ok('Potato Mine does not go on one',use(0,7) and not use(2,7))
def dig(c): click(renderer.shovel_button(w.screen).center); click(tile(g,c)); done=w.controls.selected is None; w.controls.selected=None; return done
ok('the shovel takes the plant',dig(8) and g.grid[3][8] is None and g.pads[3][8] is not None); ok('and then the pad',dig(8) and g.pads[3][8] is None); ok('and then nothing',not dig(8))
if 'tanglekelp' in N: ok('Tangle Kelp goes in the water, not on a pad or on the lawn',use(3,8) and g.grid[3][8] is not None and not use(3,7) and not use(3,0))
