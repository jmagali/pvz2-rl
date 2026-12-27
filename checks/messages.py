# The big messages before and during waves
import sys; sys.path.insert(0,'.')
import pygame; from display import renderer
from simulation import challenges; challenges.SPECIAL_LEVELS=0 # Only normal levels
from simulation.game import *; from simulation.environment import *; from display.window import Window
def ok(name,good): print('ok  ' if good else 'FAIL',name)
HUGE,FINAL='A huge wave of zombies is approaching!','Final wave!'
waves=[{'time':10,'flag':False},{'time':20,'flag':True},{'time':30,'flag':False},{'time':40,'flag':True}]
e=training_environemnt(level='random'); w=Window(e); s=w.size
real=[0]; pygame.time.get_ticks=lambda: real[0]
def level(speed,waves=waves):
    w.controls.speed=speed; w.new_game(); g=e.game; g.choose(0); g.start(); g.spawns=[{'time':999,'zombie':'basic'}]
    g.level['waves']=waves
    if not waves: del g.level['waves']
    seen=[]
    for _ in range(450):
        w.message=None; g.tick(); w.note_waves()
        if w.message: seen.append((g.seconds,w.message[0]))
    return seen
expected=[(16,HUGE),(36,HUGE),(40,FINAL)]
ok(f'4 seconds before each flag wave, and when the last wave comes: {level(1)}',level(1)==expected==level(10))
ok('none at 25x and faster',not level(25) and not level(100))
ok('none in a level without waves',not level(1,None))

level(1); g=e.game; lawn=(renderer.LAWN_LEFT,0,9*s,5*s)
def picture(message=None,progress=0): renderer.human_renderer(w.screen,g,s,w.controls,{},0,progress,(),message); return pygame.image.tobytes(w.screen.subsurface(lawn),'RGB')
plain=picture(); real[0]=1000
ok('visible for 2.5 seconds of real time',picture((HUGE,1000))!=plain and picture((HUGE,-1400))!=plain and picture((HUGE,-1500))==plain)
ok('fits on the lawn',all(renderer.message_label(text).get_width()<9*s-40 for text in (HUGE,FINAL)))
w.controls.speed=25; ok('hidden once the speed goes up',picture((HUGE,1000))==plain)
w.controls.speed=1; w.message=(HUGE,1000); w.new_game(); ok('gone in a new game',w.message is None)
