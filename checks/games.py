# What is remembered of each finished game, and that a run and the page of charts.py get it
import sys; sys.path.insert(0,'.')
import tempfile; from pathlib import Path; import numpy as np, torch
import charts, ppo; from learning.games import *; from learning.runs import read_run, save_run; from simulation.game import *; from simulation.pieces import Zombie
def ok(name,good): print('ok  ' if good else 'FAIL',name)
torch.set_num_threads(1); folder=Path(tempfile.mkdtemp())
g=Game(5,9,np.random.default_rng(0)); N=g.plant_names.index; [g.choose(N(n)) for n in ('sunflower','peashooter','cherrybomb')]; g.start(); g.sun=9999
for row,col,name in ((0,0,'sunflower'),(2,3,'sunflower'),(1,4,'peashooter')): g.recharge=[0]*len(g.plant_names); g.place(row,col,N(name))
a=g.place(1,4,N('cherrybomb')); g.remove(0,0); g.zombies=[Zombie('basic',3,1.26,190)]; g.status=LOST; r=record_of(g)
ok(f'selected plants, and how many times each was planted {r["planted"]}',r['chosen']==['sunflower','peashooter','cherrybomb'] and r['planted']=={'sunflower':2,'peashooter':1} and not a)
ok(f'the lawn at the end {r["lawn"]} {r["left"]}',r['lawn']=={'sunflower':[21],'peashooter':[13]} and r['left']=={'basic':[[3,1.3]]} and not r['won'] and not r['cut'])

ppo.PICK_SEEDS=ppo.PICK_SEEDS[:2]; ppo.TEST_SEEDS=ppo.TEST_SEEDS[:3]; ppo.ROUND_STEPS=400
def train(**more): ppo.train(1600,number_of_games=4,folder=folder,say=lambda *a,**b:None,**more)
train(); path=folder/'run_001.pt'; run=read_run(path); games,played=read_games(path,99999)
ok(f'every training game is saved once ({played})',played==len(games)>0 and all(0<x['steps']<=run['steps'] for x in games))
ok('and every game of the leaderboard test',[x['level'] for x in run['test_games']]==[1,2,3] and np.mean([x['won'] for x in run['test_games']])==run['scores']['random'][0])
train(resume_path=path); ok('resuming adds to them',read_games(path,99999)[1]>played and read_games(path,99999)[0][:played]==games)
games_path(path).open('a').write('{"half'); ok('a line that is still being written is left out',read_games(path,2)[1]==len(read_games(path,99999)[0]) and len(read_games(path,2)[0])==2)
run=read_run(path); del run['test_games']; torch.save(run,folder/'run_002.pt')
runs=charts.read_folder(folder,{}); page=charts.write_page(folder,runs,[],False).read_text(encoding='utf-8')
ok('the page gets them, and older runs have none',len(runs[0]['training_games'])==runs[0]['played'] and len(runs[0]['test_games'])==3 and runs[1]['played']==0 and runs[1]['test_games']==[] and '"special"' in page)
