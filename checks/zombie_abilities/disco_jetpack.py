def check(ok,new):
    lawn=new(); g=lawn.game; lawn.put(2,5,'wallnut'); lawn.put(2,4,'spikeweed'); z=lawn.add('disco_jetpack',x=6.1); lawn.run(9); ok('flies over plants',z.x<3.5 and z.health==320)
    lawn=new(); lawn.put(2,5,'tallnut'); z=lawn.add('disco_jetpack',x=6.1); lawn.run(9); ok('but not over a Tall-nut',5.8<z.x<6 and z.eating)
    lawn=new(); lawn.put(2,2,'peashooter'); z=lawn.add('disco_jetpack',x=8.0); lawn.run(5); ok('peas can hit him',z.health<320)
