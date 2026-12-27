def check(ok,new):
    lawn=new(jam='punk'); g=lawn.game; z=lawn.add('impunk',x=8.0); y=lawn.add('conehead',row=1,x=8.0); lawn.run(1); ok('music does not change his speed',abs(8-z.x-1/3.75)<1e-6 and abs(8-y.x-.3)<1e-6)
