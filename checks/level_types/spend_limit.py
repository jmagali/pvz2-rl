def check(ok,make,play):
    lawn=make({'spend_limit':200}); g=lawn.game; n=g.plant_names.index; g.sun=5000
    ok('spending counts',g.place(0,0,n('peashooter')) and g.sun_spent==100)
    ok('more than what is left can not be spent',not g.is_ready(n('repeater')) and g.is_ready(n('sunflower')) and g.is_ready(n('puffshroom')))
