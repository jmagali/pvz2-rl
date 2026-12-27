def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('weasel_hoarder',x=6.0); g.damage(z,60); lawn.run(.1); a=lawn.names(); g.damage(z,5); lawn.run(.1); w=[w for w in g.zombies if w.name=='ice_weasel']; ok('7 weasels in three rows once the log breaks',a==['weasel_hoarder'] and len(w)==7 and {i.row for i in w}=={1,2,3})
