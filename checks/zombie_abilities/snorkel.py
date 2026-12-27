def check(ok,new):
    lawn=new(tide=4); g=lawn.game; lawn.put(2,0,'peashooter'); z=lawn.add('snorkel',x=8.9); lawn.run(5); ok('peas fly over him under water',z.submerged and z.health==350)
    wall=lawn.put(2,6,'wallnut'); z.x=6.9; lawn.run(2); ok('he comes up to eat, and can be hit',not z.submerged and z.eating and z.health<350)
    lawn=new(tide=4); lawn.put(2,0,'cabbagepult'); z=lawn.add('snorkel',x=8.9); lawn.run(5); ok('lobbed shots hit him anyway',z.health<350)
    lawn=new(tide=2); z=lawn.add('snorkel',x=6.5); lawn.run(.2); ok('he does not dive on land',not z.submerged)
