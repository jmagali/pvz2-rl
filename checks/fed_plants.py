"""Helpers for the checks of plant food."""

def fed(new,world,name,row=2,col=2,zombies=(),run=0,look=None,**options):
    """The lawn after this plant was fed, with zombies that stand still, as (row, x) or (row, x, name)."""
    lawn=new(world,**options); g=lawn.game; p=lawn.put(row,col,name); g.plant_food=1; zs=[]
    for r,x,*kind in zombies: z=lawn.add(*(kind or ["buckethead"]),r,x); z.health=99999; z.stunned=9999; zs.append(z)
    assert g.feed(row,col),name; lawn.run(run); return lawn,g,p,zs
def lost(zs): return [round(99999-z.health) for z in zs]
