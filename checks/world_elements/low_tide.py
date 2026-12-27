def check(ok,Lawn,levels):
    lawn=Lawn('big_wave_beach',tide=1,elements={'low_tide':[]}); g=lawn.game; g.spawns=[{'time':.1,'zombie':'imp_mermaid','ambush':'low_tide'}]*20; lawn.run(.5)
    ok('they come up on the wet sand',all(2<z.x<8 and z.rising for z in g.zombies)); x=[z.x for z in g.zombies]; lawn.run(1.5); ok('and walk on after a second',all(z.x<a for a,z in zip(x,g.zombies)))
    ok('the water is out then',all(l['water']['tides'][[w['time'] for w in l['waves']].index(a['time'])]==1 for l in levels['big_wave_beach'] for a in l.get('ambushes',[])))
