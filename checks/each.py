import sys; sys.path.insert(0,'.')
import warnings; warnings.filterwarnings('ignore')
import numpy as np,pygame,torch
from gymnasium.utils.env_checker import check_env
from simulation.game import *; from simulation.environment import *; from display.window import Window; from learning.model import *; from display import renderer; import ppo
from pathlib import Path
torch.set_num_threads(1)
check_env(training_environemnt(level='random'))
e=training_environemnt(level='random'); o,_=e.reset(seed=1); m=PlantModel(len(to_layers(o)),e.choices); n=0
for _ in range(1500):
    a=m.pick_action(o,e.action_masks()); o,_,t,u,_=e.step(a)
    if t or u: n+=1; o,_=e.reset()
w=Window(e); w.controls.speed=100
for _ in range(500): w.play_step(m.pick_action(e.get_observations(),e.action_masks()))
w.controls.playing=True; w.new_game(); w.play_step(0)
ppo.PICK_SEEDS=ppo.PICK_SEEDS[:4]; ppo.TEST_SEEDS=ppo.TEST_SEEDS[:4]; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): ppo.train(1024,number_of_games=4,folder=Path('models'))
print('works:',sys.argv[1],'| plants',len(e.game.plant_types),'actions',e.action_space.n,'games finished',n)
