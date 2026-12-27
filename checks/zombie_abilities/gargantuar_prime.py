def check(ok,new):
    lawn=new(); g=lawn.game; wall=lawn.put(2,4,'primalwallnut'); z=lawn.add('gargantuar_prime',x=4.9); lawn.run(1.6); ok('smashes twice as fast as others',wall.max_health-wall.health==3000)
    lawn=new(); g=lawn.game; a,b,c=lawn.put(2,4,'wallnut'),lawn.put(2,0,'wallnut'),lawn.put(1,4,'wallnut'); z=lawn.add('gargantuar_prime',x=8.0); g.zombie_types['gargantuar_prime']['speed']=0; lawn.run(12.6); ok('its laser does 1000 to the plants in its reach',[p.max_health-p.health for p in (a,b,c)]==[1000,0,0])
    z.health=1800; g.tick(); ok('launches a Bug Bot Imp','bug_bot_imp' in lawn.names())
