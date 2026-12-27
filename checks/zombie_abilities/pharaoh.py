def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('pharaoh'); g.stun(z,5); g.freeze(z,5); g.push_back(z,3); lawn.run(1); ok('nothing holds him in his sarcophagus',abs(z.x-8.8)<1e-6 and not z.chilled)
    chili=lawn.put(2,8,'chilibean'); lawn.run(1); ok('not even a Chili Bean',z.health==1490); g.lose(chili)
    g.damage(z,1200); g.tick(); x=z.x; lawn.run(1); ok('without it he is faster and can be held',round(x-z.x,2) in (.27,.26)); g.stun(z,5); ok('and stunned',z.stunned==50)
