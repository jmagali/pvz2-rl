"""Plants that a person has to click: Magnifying Grass and Banana Launcher. Coconut Cannon is in rules3.py and click3.py."""
import sys; sys.path[:0]=['.','checks']
import pygame
from display import renderer
from display.window import Window
from simulation import challenges
from simulation.environment import training_environemnt
from simulation.pieces import Grave
from zombies import Lawn
challenges.SPECIAL_LEVELS=0 # Only normal levels
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def lawn(*zombies,world='wild_west'):
    l=Lawn(world); g=l.game; g.auto_collect=False; zs=[l.add('buckethead',r,x) for r,x in zombies]
    for z in zs: z.stunned=99999
    return l,g,zs
def window(name):
    w=Window(training_environemnt(level='level_1')); w.controls.playing=True; w.new_game(); g=w.env.game; g.choose(g.plant_names.index(name)); g.start(); g.sun=2000; return w,g
def click(w,*cells):
    for r,c in cells: pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONDOWN,pos=(renderer.LAWN_LEFT+c*w.size+60,r*w.size+60),button=1))
    w.play_step(0); renderer.human_renderer(w.screen,g,w.size,w.controls,{},0,.5)

l,g,zs=lawn((2,5),(2,6),(1,5)); l.put(2,1,'magnifyinggrass'); g.sun=120; l.run(3); ok('Magnifying Grass waits for a click',zs[0].health==1290 and g.sun==120)
a=g.fire(2,1); b=g.fire(2,1); l.run(1.5); ok('50 sun for 550 damage to the first zombie',a and not b and g.sun==70 and [z.health for z in zs]==[740,1290,1290])
g.fire(2,1); l.run(1); ok('not without enough sun',g.sun==20 and not g.fire(2,1)); g.sun=500; g.level['spend_limit']=120; ok('and not over the limit of a special level',not g.fire(2,1) and g.sun_spent==100)
l,g,zs=lawn((2,6)); g.graves[2,4]=Grave(2,4); l.put(2,1,'magnifyinggrass'); g.fire(2,1); l.run(2); ok('graves stop it',zs[0].health==1290 and g.graves[2,4].health==150)
w,g=window('magnifyinggrass'); g.place(2,1,g.chosen[0]); sun=g.sun; click(w,(2,1)); ok('one click fires it',g.sun==sun-50 and len(g.projectiles)==1)

l,g,zs=lawn((4,7),(4,6),(4,8),(3,7),(4,5)); l.put(0,0,'bananalauncher'); g.graves[4,7]=Grave(4,7); g.fire(0,0); ok('Banana Launcher needs a target',g.grid[0][0].timer==0)
a=g.fire(0,0,(4,7)); b=g.fire(0,0,(4,7)); l.run(1.2); ok('it hits any tile and the ones on both sides, over everything',a and not b and [z.health for z in zs]==[90,90,90,1290,1290] and not g.graves)
l.run(18.5); a=g.can_fire(0,0); l.run(.5); ok('and reloads in 20 s',not a and g.can_fire(0,0))
l=Lawn('wild_west',elements={'minecarts':[{"col":1,"rows":[0,4],"cart":0}]}); g=l.game; n=g.plant_names.index; ok('not in a minecart',g.tile_kind(0,1)=='cart' and g.fits(0,1,n('peashooter')) and not g.fits(0,1,n('bananalauncher')))
w,g=window('bananalauncher'); g.place(2,1,g.chosen[0]); click(w,(2,1)); a=w.controls.selected; click(w,(4,7)); ok('the first click aims and the second fires',a==renderer.AIM and w.controls.selected is None and g.grid[2][1].timer>0)
