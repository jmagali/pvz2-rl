def check(ok,Lawn,levels):
    ok('Lost Pilots only come like this',all(('ambush' in s)>=(s['zombie']=='lost_pilot') for l in levels['lost_city'] for s in l['spawns']) and any(s['zombie']=='lost_pilot' for l in levels['lost_city'] for s in l['spawns']))
    lawn=Lawn('lost_city',elements={'parachute_rain':[]}); g=lawn.game; g.spawns=[{'time':.1,'zombie':'lost_pilot','ambush':'parachute_rain'}]*8; lawn.run(4)
    ok('they hang over the middle of the lawn at first',all(3<z.x<8 and z.flying for z in g.zombies) and len({z.row for z in g.zombies})>1); lawn.run(4); ok('and then walk',all(not z.flying for z in g.zombies))
