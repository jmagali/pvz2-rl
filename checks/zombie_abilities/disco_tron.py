def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('disco_tron'); lawn.run(5.9); x=z.x; lawn.run(5); a=lawn.names(); ok('dances for 5 seconds',abs(x-z.x)<.03); lawn.run(.2); ok('then four jetpack zombies come',a==['disco_tron'] and lawn.names().count('disco_jetpack')==4); lawn.run(15); ok('and four more 15 seconds later',lawn.names().count('disco_jetpack')==8)
