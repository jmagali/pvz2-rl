def check(ok,new):
    lawn=new(jam='rap'); g=lawn.game; z=lawn.add('breakdancer',x=6.0); y=lawn.add('basic',x=6.3); lawn.run(.8); ok('kicks a zombie forward',y.x<4.9 and y.flight is None)
    a=lawn.add('breakdancer',row=0,x=8.0); lawn.run(1); fast=8-a.x; g.level['jams'][0]['jam']='eight_bit'; x=a.x; lawn.run(1); ok('and is one and a half times as fast during rap',abs(fast/(x-a.x)-1.5)<.05)
