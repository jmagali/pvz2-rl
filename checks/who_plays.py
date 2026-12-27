# Which model is playing, in the bar on the left and in the title of the window
import sys; sys.path.insert(0,'.')
import pygame; from pathlib import Path; from display import renderer; import train
from simulation.game import *; from simulation.environment import *; from display.window import Window
from learning import runs; from learning.model import PlantModel
def ok(name,good): print('ok  ' if good else 'FAIL',name)

e=training_environemnt(level='random'); e.reset(seed=1); m=PlantModel(**runs.game_settings())
def saved(name,scores): return Path(name+'.pt'),{'settings':m.settings,'weights':m.state_dict(),'scores':scores}
tested,untested=saved('run_003',{'random':(.79,1.2),'level_1':(1.,2.)}),saved('run_004',{})
runs.ranked_runs=lambda: [tested,untested]; runs.find_run=lambda name: Path(name+'.pt'); runs.read_run=lambda path: dict((tested,untested))[path]
play,name=train.load_player(e,False); ok(f'the best model with its test score: {name}',name=='run_003 (79% wins)' and e.action_masks()[play(e.get_observations())])
ok('only the name while it is untested',train.load_player(e,False,'run_004')[1]=='run_004')
ok('random moves when asked for',train.load_player(e,True)[1]=='random moves')
runs.ranked_runs=lambda: []; play,none=train.load_player(e,False); ok('and when there is no model',none=='random moves' and e.action_masks()[play(None)])

w=Window(e,player_name=name); title=lambda: pygame.display.get_caption()[0]
drawn=[]; real=renderer.draw_player; renderer.draw_player=lambda screen,name: (drawn.append(name),real(screen,name))
def key(k): pygame.event.post(pygame.event.Event(pygame.KEYDOWN,key=k,unicode='')); [w.play_step(0) for _ in range(2)]
w.play_step(0); ok('the window shows the model',drawn[-1]==name and title().endswith(name))
key(pygame.K_p); ok('"You" when a person takes over',drawn[-1]=='You' and title().endswith('You'))
key(pygame.K_p); ok('and the model again after that',drawn[-1]==name and title().endswith(name))
box=renderer.player_label(w.screen); others=[renderer.seed_packet(i) for i in range(SEED_SLOTS)]+[renderer.shovel_button(w.screen),renderer.player_button(w.screen)]
ok('its place overlaps nothing',box.height>=40 and box.collidelist(others)==-1)
def outside():
    copy=w.screen.copy(); copy.fill('black',box); return pygame.image.tobytes(copy,'RGB')
before=outside(); real(w.screen,'a_name_that_is_far_too_long_for_the_bar_on_the_left_of_the_lawn (100% wins)'); ok('a long name stays inside it',outside()==before)
