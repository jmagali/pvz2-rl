def check(ok,make,play):
    lawn=make({'mold':[[r,0] for r in range(5)]}); g=lawn.game; n=g.plant_names.index
    ok('nothing can be planted on it',not g.can_place(2,0,n('peashooter')) and not g.can_place(2,0,n('lilypad')) and g.can_place(2,1,n('peashooter')))
    z=lawn.add('basic',2,.8); lawn.run(2); ok('zombies walk over it',z.x<.8)
