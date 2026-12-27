def check(ok,make,play):
    def end(gap):
        lawn=make({'quick_kills':[3,5]}); g=lawn.game
        for row in range(3): g.damage(lawn.add('basic',row),9999); lawn.run(gap)
        g.next_spawn=len(g.spawns); lawn.run(.1); return g.status
    ok('fast enough wins, too slow loses',end(1)=='won' and end(4)=='lost')
    lawn=make({'quick_kills':[3,5]}); g=lawn.game; [g.damage(lawn.add('barrel',r),99999) for r in range(3)]; lawn.run(.2); ok('things do not count',g.most_kills==0)
    good=all(sum(s['time']>=l['waves'][-1]['time'] for s in l['spawns'])>l['quick_kills'][0] for l in play['quick_kills']); ok('the last wave always has enough zombies',good)
