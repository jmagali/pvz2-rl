import sys; sys.path.insert(0,'.')
import pygame,renderer
from train import *; from window import Window
from game import CHOOSING
e=training_environemnt(level='random'); w=Window(e); w.controls.speed=100
def click(p): pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=p,button=1)); [w.play_step(0) for _ in range(25)]
def key(k): pygame.event.post(pygame.event.Event(pygame.KEYDOWN,key=k,unicode='')); [w.play_step(0) for _ in range(25)]
c=renderer.choice_cards(w.screen,e.game)
click(c[0].center); print('ignored while the AI plays',e.game.chosen==[])
key(pygame.K_p); click(renderer.start_button(w.screen).center); print('cannot start without plants',e.game.status==CHOOSING)
click(c[7].center); click(c[1].center); click(c[1].center); click(c[5].center); print('chosen by click',e.game.chosen==[7,5]); click(renderer.seed_packet(0).center); print('put back from the bar',e.game.chosen==[5]); w.controls.speed=1
pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=renderer.start_button(w.screen).center,button=1)); w.play_step(0); g=e.game; print('started',g.status==PLAYING,'steps count only play',e.steps<=1)
pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=(renderer.SIDEBAR_WIDTH+30,3*w.size+60),button=1)); w.play_step(0); print('mower released by click',g.mowers[3] is None or g.mowers[3].moving,'others wait',all(m and not m.moving for i,m in enumerate(g.mowers) if i!=3))
g.sun=500; [pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=p,button=1)) for p in (renderer.seed_packet(0).center,(renderer.LAWN_LEFT+2*w.size+60,60))]; w.play_step(0); print('placed bonk choy',g.grid[0][2] is not None and g.grid[0][2].type==5)
