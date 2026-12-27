def check(ok,make,play):
    lawn=make({'max_plants':3}); g=lawn.game; n=g.plant_names.index; [lawn.put(r,1,'peashooter') for r in range(2)]
    ok('the third one is allowed',g.place(3,3,n('wallnut'))); ok('the fourth is not',not g.can_place(4,4,n('repeater')) and not g.is_ready(n('repeater')))
    g.remove(0,1); ok('one can come when another is gone',g.can_place(4,4,n('repeater')))
