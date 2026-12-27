def check(ok,new):
    lawn=new(); g=lawn.game; z=lawn.add('chicken_wrangler',x=6.0); lawn.run(.5); a=lawn.names(); g.damage(z,80); lawn.run(.1); hens=[h for h in g.zombies if h.name=='chicken']; ok('13 chickens in three rows once his wire breaks',a==['chicken_wrangler'] and len(hens)==13 and {h.row for h in hens}=={1,2,3})
    lawn=new(); g=lawn.game; z=lawn.add('chicken_wrangler',x=6.0); g.stun(z,2); g.damage(z,100); lawn.run(1); a=lawn.names(); g.damage(z,90); lawn.run(1); ok('none if he dies while he is stunned',a==['chicken_wrangler'] and not g.zombies)
    lawn=new(); lawn.put(2,5,'wallnut'); z=lawn.add('chicken_wrangler',x=6.1); lawn.run(1); ok('or when he gets to a plant',lawn.names().count('chicken')==13)
