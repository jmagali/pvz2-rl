import numpy as np
from simulation.environment import training_environemnt
def check(ok,Lawn,levels):
    data=[{'col':2,'rows':[1,4],'cart':3},{'col':5,'rows':[0,1],'cart':0}]; lawn=Lawn('wild_west',elements={'minecarts':data}); g=lawn.game; n=g.plant_names.index
    ok('plants only go into the cart',[g.fits(r,2,n('peashooter')) for r in range(5)]==[True,False,False,True,False])
    ok('Lava Guava would melt it',not g.fits(3,2,n('lavaguava')) and not g.tiles_for(n('lavaguava'))[3][2] and g.fits(0,2,n('lavaguava')))
    p=lawn.put(3,2,'peashooter'); p.frost=2; ok('it moves along its own rail with its plant',g.can_move_cart(1,2) and g.move_cart(1,2) and g.grid[1][2] is p and p.row==1 and not g.grid[3][2] and p.frost==2)
    ok('but not off it, or to where it is',not g.can_move_cart(0,2) and not g.can_move_cart(1,2) and not g.can_move_cart(4,5) and g.move_cart(4,2))
    z=lawn.add('basic',4,8); h=z.health; lawn.run(6); ok('and shoots along its new row',z.health<h)
    from simulation.pieces import Ice
    g.ice[4,2]=Ice(4,2); g.move_cart(2,2); lawn.run(.5); ok('ice moves along too',(2,2) in g.ice and (4,2) not in g.ice)
    e=training_environemnt(level='wild_west'); e.reset(seed=3); e.game=g; m=e.action_masks()[1:e.first_choose_action].reshape(5,9,e.choices)
    ok('the AI can move carts',m[:,2,-1].tolist()==[False,True,False,True,True] and m[:,5,-1].tolist()==[False,True,False,False,False]); e.start_step(1+(4*9+2)*e.choices+e.choices-1); ok('and does',g.grid[4][2] is p)
    from display.controls import Controls
    c=Controls(); c.playing=True; c.use_selected(g,4,2); c.use_selected(g,1,2); ok('a person clicks the cart and then its new row',g.grid[1][2] is p and c.selected is None)
    c.use_selected(g,1,2); c.use_selected(g,0,2); ok('a click off the rail does nothing',g.grid[1][2] is p and c.selected is not None)
