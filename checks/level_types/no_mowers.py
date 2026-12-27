def check(ok,make,play):
    lawn=make({'no_mowers':True}); g=lawn.game; ok('there are none',not any(g.mowers)); lawn.add('basic',2,.1); lawn.run(2); ok('the first zombie in the house loses the level',g.status=='lost')
