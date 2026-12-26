import sys; sys.path.insert(0,'.')
import pygame,renderer
from train import *; from window import Window; from game import Zombie
e=training_environemnt(level='random'); w=Window(e); g=e.game; w.controls.playing=True; w.controls.speed=4
def click(*ps): [pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=p,button=1)) for p in ps]; w.play_step(0)
click(renderer.choice_cards(w.screen,g)[15].center,renderer.start_button(w.screen).center); g.sun=900; cell=(renderer.LAWN_LEFT+w.size+60,2*w.size+60)
click(renderer.seed_packet(0).center,cell); print('cannon planted by click',g.grid[2][1] is not None)
g.zombies=[Zombie('conehead',2,5.,560),Zombie('basic',1,5.,190),Zombie('buckethead',3,5.,1290)]; click(cell); print('fired by click',g.grid[2][1].timer>0)
renderer.human_renderer(w.screen,g,w.size,w.controls,{},1.,.5); pygame.image.save(w.screen,sys.argv[1]+'/cannon.png')
