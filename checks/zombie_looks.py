"""Whether every zombie can be drawn, in all its states, with the effects it shows."""
import os,sys; sys.path[:0]=['.','checks']; os.environ.setdefault('SDL_VIDEODRIVER','dummy')
import pygame
from display import renderer
from display.renderer import draw_lawn,draw_pieces,draw_zombie,make_model,zombie_size
from display.zombie_models import BLOCK_MODELS,SPELL_MODELS,ZOMBIE_EFFECTS,ZOMBIE_MODELS
from display.zombie_models.shared import Look,TINTS
from simulation.attributes import LEVEL_WORLDS,SHARED,load_attributes
from zombies import Lawn,ok

types=load_attributes('zombies'); pygame.init(); size=60
screen=pygame.display.set_mode((renderer.LAWN_LEFT+9*size,5*size))
ok('every special zombie has a drawing of its own',all(name in ZOMBIE_MODELS for name,s in types.items() if s['world']!=SHARED))
for name,stats in types.items():
    world=stats['world'] if stats['world']!=SHARED else LEVEL_WORLDS[0]
    for state in range(4):
        for tint in (None,*TINTS): make_model(draw_zombie,size,name,Look(3*state,state%2==0,tint,state,world,state%2))
ok(f'all {len(types)} kinds can be drawn in all states',True)
for world in LEVEL_WORLDS:
    for jam in ('punk','pop','rap','eight_bit','metal') if world=='neon_mixtape_tour' else (None,):
        lawn=Lawn(world,jam=jam); game=lawn.game; shown=set()
        for i,name in enumerate(name for name,s in types.items() if s['world']==world): lawn.add(name,i%5,8.0+i%3*.3)
        for row in range(5):
            for col,plant in enumerate(('sunflower','peashooter','cabbagepult','wallnut','peashooter')): lawn.put(row,col,plant)
        for tick in range(300):
            game.tick(); shown|={effect.kind for effect in game.effects}
            if tick%4==0: draw_lawn(screen,5,9,size,world); draw_pieces(screen,game,size,.5)
        ok(f'a game with all zombies of {world} can be drawn',shown<=set(renderer.EFFECTS))
