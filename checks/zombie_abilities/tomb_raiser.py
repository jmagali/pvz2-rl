def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('tomb_raiser'); lawn.run(3.1); ok('two bones make two graves, the first one in his row',len(g.graves)==2 and (2,6) in g.graves)
    z.stunned=0; g.zombie_types['tomb_raiser']['speed']=0; lawn.run(60); ok('and never more than six',len(g.graves)==6)
