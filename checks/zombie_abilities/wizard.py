def check(ok,new):
    lawn=new(); g=lawn.game; near,far=lawn.put(1,5,'peashooter'),lawn.put(2,1,'peashooter'); other=lawn.put(4,7,'peashooter'); z=lawn.add('wizard'); lawn.run(6.9); a=near.enchanted; lawn.run(2.2); ok('turns the plant furthest to the right around his row into a sheep',a is None and near.enchanted is z and other.enchanted is None and g.is_frozen(near))
    y=lawn.add('conehead',row=1,x=7.0); g.stun(y,99); lawn.run(3); ok('which does nothing',y.health==560); lawn.run(10); ok('then the next one',far.enchanted is z)
    g.damage(z,490); lawn.run(4); ok('until he dies',near.enchanted is None and not g.stuck and y.health<560 or y.health<=0)
