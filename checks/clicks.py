import sys; sys.path.insert(0,'.')
import pygame; from display import renderer
from simulation.game import *; from simulation.environment import *; from display.window import Window
from simulation.game import CHOOSING
e=training_environemnt(level='level_1'); w=Window(e); w.controls.speed=100; N=e.game.plant_names
def click(p): pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=p,button=1)); [w.play_step(0) for _ in range(25)]
def key(k): pygame.event.post(pygame.event.Event(pygame.KEYDOWN,key=k,unicode='')); [w.play_step(0) for _ in range(25)]
c=renderer.choice_cards(w.screen,e.game)
click(c[0].center); print('ignored while the AI plays',e.game.chosen==[])
key(pygame.K_p); click(renderer.start_button(w.screen).center); print('cannot start without plants',e.game.status==CHOOSING)
twin,sunflower,bonk=(N.index(n) for n in ('twinsunflower','sunflower','bonkchoy')); click(c[twin].center); click(c[sunflower].center); click(c[sunflower].center); click(c[bonk].center); print('chosen by click',e.game.chosen==[twin,bonk]); click(renderer.seed_packet(0).center); print('put back from the bar',e.game.chosen==[bonk]); w.controls.speed=1; w.tick_progress=0
pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=renderer.start_button(w.screen).center,button=1)); w.play_step(0); g=e.game; print('started',g.status==PLAYING,'steps count only play',e.steps<=1)
pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=(renderer.SIDEBAR_WIDTH+30,3*w.size+60),button=1)); w.play_step(0); print('mower released by click',g.mowers[3] is None or g.mowers[3].moving,'others wait',all(m and not m.moving for i,m in enumerate(g.mowers) if i!=3))
g.sun=500; [pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=p,button=1)) for p in (renderer.seed_packet(0).center,(renderer.LAWN_LEFT+2*w.size+60,60))]; w.play_step(0); print('placed bonk choy',g.grid[0][2] is not None and g.grid[0][2].type==bonk)
