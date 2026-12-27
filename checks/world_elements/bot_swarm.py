def check(ok,Lawn,levels):
    lawn=Lawn('far_future',elements={'bot_swarm':[]}); g=lawn.game; g.spawns=[{'time':.1,'zombie':'bug_bot_imp','ambush':'bot_swarm'}]*8; lawn.run(.6)
    ok('nothing can hit them in the air',len(g.zombies)==8 and all(z.flight for z in g.zombies)); lawn.run(1); x=[z.x for z in g.zombies]
    ok('they land in the middle of the lawn',all(3<a<8 and not z.flight for a,z in zip(x,g.zombies))); lawn.run(.3); ok('and stand still at first',x==[z.x for z in g.zombies]); lawn.run(1.5); ok('before they walk',all(z.x<a for a,z in zip(x,g.zombies)))
