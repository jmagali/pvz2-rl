def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,0,'cabbagepult'); z=lawn.add('parasol',x=8.0); y=lawn.add('basic',x=8.9); lawn.run(5); ok('lobbed shots bounce off for her and everyone behind her',z.health==350 and y.health==190); lawn.put(2,1,'peashooter'); lawn.run(3); ok('peas do not',z.health<350)
