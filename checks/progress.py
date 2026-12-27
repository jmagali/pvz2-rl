# The bar below the lawn that shows how far the level is
import sys; sys.path.insert(0,'.')
import pygame; from display import renderer
from simulation import challenges; challenges.SPECIAL_LEVELS=0 # Only normal levels
from simulation.game import *; from simulation.environment import *; from display.window import Window
def ok(name,good): print('ok  ' if good else 'FAIL',name)
def near(a,b): return abs(a-b)<1e-9

g=Game(5,9,np.random.default_rng(0),RANDOM_LEVEL); g.waves=[{'time':20,'flag':False},{'time':40,'flag':True},{'time':50,'flag':False},{'time':70.5,'flag':True}]
def at(seconds): g.ticks=round(seconds*10); return g.progress
ok('empty at the start, then 1/4 for each of 4 waves',[at(t) for t in (0,20,40,50)]==[0,.25,.5,.75])
ok('evenly in between',near(at(10),.125) and near(at(35),.4375) and near(at(45),.625))
ok('full from the moment the last wave comes',at(70.4)<1 and at(70.5)==1 and at(500)==1)
ok('level_1 has no waves, so it uses the times of its zombies',len(Game(5,9,np.random.default_rng(0)).waves)==13)

e=training_environemnt(level='random'); w=Window(e); w.controls.playing=True; w.new_game(); g=e.game; s=w.size
bar=renderer.progress_bar(g,s); mid=bar.top+5
def picture(): renderer.human_renderer(w.screen,g,s,w.controls,{},0); return w.screen
def filled(x): return picture().get_at((x,mid))==renderer.PROGRESS_COLOUR
ok('hidden while choosing plants',not filled(bar.right-5) and picture().get_at((bar.left+3,mid))!=renderer.SLOT_COLOUR)
ok('the button to start fits in the window',w.screen.get_rect().contains(renderer.start_button(w.screen)))
boxes=[renderer.seed_packet(i) for i in range(SEED_SLOTS)]+[renderer.shovel_button(w.screen),renderer.player_button(w.screen)]+list(renderer.speed_buttons(w.screen).values())
ok('nothing in the bar on the left overlaps',all(box.collidelist(boxes[:i])==-1 for i,box in enumerate(boxes)) and all(w.screen.get_rect().contains(box) for box in boxes))
g.choose(0); g.start(); g.waves=[{'time':20,'flag':False},{'time':40,'flag':True},{'time':50,'flag':False},{'time':70,'flag':True}]
g.ticks=300; third=bar.right-round(bar.width*.375)
ok('fills from the right to the left',filled(bar.right-5) and filled(third+20) and not filled(third-20) and not filled(bar.left+30))
def flag(x,y): return picture().get_at((x+6,bar.top+y))==renderer.FLAG_COLOUR
half=bar.right-round(bar.width*.5)
down=flag(half,4),flag(half,-9); g.ticks=480; up=flag(half,4),flag(half,-9)
ok('a flag goes up when its wave comes',down==(True,False) and up==(False,True) and flag(bar.left,4) and not flag(bar.left,-9))
below=(bar.centerx,bar.centery)
ok('the strip is not part of the lawn',renderer.cell_at(g,s,below) is None and renderer.mower_at(g,s,(renderer.SIDEBAR_WIDTH+9,below[1])) is None and renderer.cell_at(g,s,(bar.centerx,5*s-1))[0]==4)
g.sun=500; w.controls.selected=0; w.controls.click(below,w.screen,g,s); ok('clicking it does nothing',not g.plants and w.controls.selected==0)
g.status=LOST; ok('and does not start a new game',not w.controls.click(below,w.screen,g,s))
