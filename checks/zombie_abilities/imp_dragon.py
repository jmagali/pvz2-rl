def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('imp_dragon',x=4.0); lawn.put(2,4,'cherrybomb'); lawn.put(0,0,'jalapeno'); lawn.run(1.5); ok('a Cherry Bomb does nothing to him',z.health==190); g.damage(z,20); ok('but peas do',z.health==170)
