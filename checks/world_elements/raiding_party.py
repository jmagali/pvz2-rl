def check(ok,Lawn,levels):
    lawn=Lawn('pirate_seas',elements={'raiding_party':[]}); g=lawn.game; g.spawns=[{'time':.1,'zombie':'swashbuckler','ambush':'raiding_party'}]*6; lawn.run(3)
    ok('all of them land on the lawn',len(g.zombies)==6 and all(2.5<z.x<=3.3 for z in g.zombies))
