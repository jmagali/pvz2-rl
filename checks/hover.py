import sys; sys.path.insert(0,'.')
import pygame; from display import renderer
from simulation.game import *; from simulation.environment import *; from display.window import Window
from simulation.game import Sun
def ok(n,c): print('ok  ' if c else 'FAIL',n)
e=training_environemnt(level='level_1'); w=Window(e); w.controls.playing=True; w.new_game(); g=e.game; w.controls.speed=4
for i in (0,1,7): g.choose(i)
g.start(); g.graves.clear(); g.rising_graves.clear(); g.spawns=g.spawns[:1]; g.spawns[0]['time']=9999
where=[(5,5),False]
pygame.mouse.get_pos=lambda: where[0]
pygame.mouse.get_focused=lambda: where[1]
at=lambda x,y:(round(renderer.LAWN_LEFT+x*w.size),round(y*w.size))
def lying(x,y): s=Sun(50,(x,y),(x,y),1,0); g.suns.append(s); return s
def move(p): pygame.event.post(pygame.event.Event(pygame.MOUSEMOTION,pos=p,rel=(0,0),buttons=(0,0,0)))
s=lying(3.5,2.5); n=g.sun; w.play_step(0); ok('stays while the mouse is elsewhere',g.sun==n)
move(at(3.5,2.5)); move(at(8,4.5)); w.play_step(0); ok('picked up when the mouse only passes over it',g.sun==n+50)
a,b=lying(1.5,1.5),lying(2.5,1.5); n=g.sun; move(at(1.5,1.5)); move(at(2.5,1.5)); w.play_step(0); ok('one sweep picks up several',g.sun==n+100)
where[:]=[at(6.5,3),True]; s=Sun(50,(6.5,0.),(6.5,4.5),35,0); g.suns.append(s); n=g.sun
for _ in range(9): w.play_step(0)
ok('falls onto a mouse that is not moving',g.sun>=n+50 and s.flying is not None or s not in g.suns)
where[1]=False; s=lying(6.5,3); n=g.sun; w.play_step(0); ok('not when the mouse has left the window',s.flying is None)
g.suns.clear(); g.sun=500; s=lying(4.5,2.5); w.controls.selected=0; w.controls.click(at(4.5,2.5),w.screen,g,w.size); ok('a click plants, also where sun lies',g.grid[2][4] is not None)
w.controls.playing=False; n=g.sun; w.controls.hover(at(4.5,2.5),g,w.size); ok('does nothing while the AI plays',g.sun==n)
