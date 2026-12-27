def check(ok,Lawn,levels):
    lawn=Lawn('frostbite_caves',elements={'sliders':[['up',2,5],['down',0,4]]}); g=lawn.game; z,s=lawn.add('basic',2,5.9),lawn.add('basic',2,5.9); s.storm=3.4; f=lawn.add('balloon',0,4.8)
    lawn.run(4); ok('it sends zombies one row up',z.row==1 and z in g.zombies); ok('but not in a storm, or what flies',s.row==2 and f.row==0)
    lawn=Lawn('frostbite_caves',elements={'sliders':[['down',0,4]]}); g=lawn.game; t=lawn.add('troglobite',0,6); n=len(t.load); lawn.run(14); ok('and what a zombie pushes goes along',n>0 and t.row==1 and all(b.row==1 for b in t.load))
    ok('nothing can be planted on it',not g.fits(0,4,0))
    made=[l['sliders'] for l in levels['frostbite_caves'] if 'sliders' in l]; sizes=[len(m) for m in made]; ok(f'levels have 2 to 6 of them that point onto the lawn {sum(sizes)/len(sizes):.1f}',min(sizes)>=2 and max(sizes)==6 and all(0<=r+(1 if w=='down' else -1)<5 for m in made for w,r,c in m))
