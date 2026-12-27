# Plants that a level doesn't allow: for the AI, for a person who clicks, and in the plant chooser
import sys; sys.path.insert(0,'.')
from simulation import challenges; challenges.SPECIAL_LEVELS=0 # Only normal levels
import pygame; from display import renderer
from simulation.game import *; from simulation.environment import *; from display.window import Window
def ok(name,good): print('ok  ' if good else 'FAIL',name)
BLOCKED={'lilypad':lambda l:'water' not in l,'tanglekelp':lambda l:'water' not in l,'gravebuster':lambda l:'graves' not in l,'hotpotato':lambda l:'wind' not in l,'perfumeshroom':lambda l:'dinosaurs' not in l,
         'sunflower':lambda l:'night' in l,'twinsunflower':lambda l:'night' in l,'primalsunflower':lambda l:'night' in l}
e=training_environemnt(level='random'); w=Window(e); right={name:0 for name in ('ai','person','chooser')}; levels=300; kinds=set()
for seed in range(levels):
    e.reset(seed=seed); g=e.game; N=g.plant_names; blocked={n for n,rule in BLOCKED.items() if rule(g.level)}; kinds.add(tuple(k for k in ('night','graves','water','wind') if k in g.level))
    mask=e.action_masks()[e.first_choose_action:]
    right['ai']+={n for n,good in zip(N,mask) if not good}==blocked|{n for n,s in zip(N,g.plant_types) if s['manual']}
    right['chooser']+={n for i,n in enumerate(N) if i not in renderer.choice_cards(w.screen,g)}==blocked
    right['person']+=not any(g.choose(N.index(n)) for n in blocked) and g.chosen==[]
for who,text in (('ai','the AI can\'t pick'),('person','a person can\'t bring'),('chooser','the chooser doesn\'t show')): ok(f'{text} blocked plants, and nothing else is missing ({right[who]} of {levels} levels)',right[who]==levels)
ok(f'tried in every kind of level: {len(kinds)}',len(kinds)==6)
