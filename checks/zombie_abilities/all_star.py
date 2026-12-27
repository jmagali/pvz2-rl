def check(ok,new):
    lawn=new(); g=lawn.game; wall=lawn.put(2,5,'wallnut'); z=lawn.add('all_star',x=8.0); lawn.run(1.15); ok('runs into the first plant with 1500',1500<=wall.max_health-wall.health<=1600 and z.stage==1); g.grid[2][5]=None; x=z.x; lawn.run(1); ok('and walks slowly after that',x-z.x<.16)
    if 'super_fan_imp' in g.zombie_types: y=lawn.add('all_star',row=0,x=7.0); y.pace=.01; imp=lawn.add('super_fan_imp',row=0,x=6.9); lawn.run(1.4); ok('kicks Super-Fan Imps to the first three columns',imp.x<2.4)
