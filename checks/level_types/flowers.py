def check(ok,make,play):
    def after(name,x,seconds=2,**change):
        lawn=make({'flowers':3}); z=lawn.add(name,2,x); [setattr(z,k,v) for k,v in change.items()]; lawn.run(seconds); return lawn.game.status
    ok('a zombie on it loses the level, with all lawn mowers there',after('basic',3.1)=='lost' and after('basic',3.8)=='playing')
    ok('flying ones and things may pass',after('seagull',3.2)=='playing' and after('barrel',3.05,.3)=='playing')
    lawn=make({'flowers':3}); lawn.put(2,2,'wallnut'); lawn.add('basic',2,2.2); lawn.run(1); ok('one that is behind it already does no harm',lawn.game.status=='playing')
