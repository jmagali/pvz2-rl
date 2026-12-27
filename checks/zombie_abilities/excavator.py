def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,0,'peashooter'); z=lawn.add('excavator',x=7.0); y=lawn.add('basic',x=8.0); g.zombie_types['excavator']['speed']=0; lawn.run(4); ok('his shovel stops peas for him and everyone behind him',z.health==350 and y.health==190)
    lawn=new(); g=lawn.game; lawn.put(2,0,'cabbagepult'); z=lawn.add('excavator',x=8.0); lawn.run(3); ok('but not lobbed shots',z.health<350)
    lawn=new(); g=lawn.game; a,b,c=lawn.put(2,3,'wallnut'),lawn.put(1,7,'wallnut'),lawn.put(0,8,'wallnut'); [lawn.add('excavator',row=r,x=x) for r,x in ((2,3.9),(1,7.9),(0,8.9))]; lawn.run(1.1); ok('throws plants three tiles back, at most to the last column, and from there off the lawn',g.grid[2][6] is a and g.grid[1][8] is b and c not in g.plants)
    lawn=new(); g=lawn.game; z=lawn.add('excavator',x=3.0); lawn.put(2,0,'magnetshroom'); lawn.run(1); ok('Magnet-shroom takes the shovel',z.gear==0 and z.name=='excavator')
