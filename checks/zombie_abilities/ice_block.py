def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('troglobite',x=5.0); g.damage(z.load[0],600); lawn.run(.2); ok('a Yeti Imp gets out when it breaks',lawn.names().count('yeti_imp')==1 and len(z.load)==2); g.damage(z,470); lawn.run(9); a=lawn.names().count('ice_block'); lawn.run(1.5); ok('the others melt after a while without him',a==2 and lawn.names()==['yeti_imp']*3)
