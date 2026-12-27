def check(ok,new):
    lawn=new(); g=lawn.game; pea=lawn.put(2,0,'peashooter'); board=lawn.add('surfboard',x=3.2); z=lawn.add('conehead',x=5.0); lawn.run(2); ok('stops peas',board.health<700 and z.health==560); lawn.game.zombies=[board]; g.next_spawn=1; g.tick(); ok('and does not have to be gone to win',g.status=='won')
