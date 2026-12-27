from fed_plants import fed,lost
def check(ok,new):
    lawn,g,p,zs=fed(new,'big_wave_beach','bowlingbulb',zombies=[(2,4)],run=3); ok(f'Bowling Bulb: three of 600 {lost(zs)}',1800<=lost(zs)[0]<=2100)
    lawn,g,p,zs=fed(new,'big_wave_beach','guacodile',zombies=[(2,3),(2,7)],run=3.2); ok(f'Guacodile pushes back and sends two small ones {lost(zs)}',all(x>=300 for x in lost(zs)) and zs[0].x==4 and g.grid[2][2] is p)
    lawn=new('big_wave_beach',tide=6); g=lawn.game; pad=lawn.put(2,5,'lilypad'); old=lawn.put(1,5,'lilypad'); old.health=9; s=lawn.put(2,5,'sunflower'); g.plant_food=1; g.feed(2,5); ok('Lily Pad makes and heals pads around it, and the plant on it eats too',sorted((q.row,q.col) for q in g.lily_pads)==[(1,5),(2,4),(2,5),(2,6),(3,5)] and old.health>9 and g.sun==9999+150)
    lawn=new('big_wave_beach',tide=6); g=lawn.game; lawn.put(0,5,'tanglekelp'); zs=[lawn.add('basic',r,x) for r,x in ((1,5),(2,6),(3,7),(4,1))]; giant=lawn.add('deep_sea_gargantuar',0,8); h=giant.health; g.plant_food=1; g.feed(0,5); g.tick(); ok('Tangle Kelp takes everyone in the water, and hurts Gargantuars',[z in g.zombies for z in zs]==[False]*3+[True] and giant.health==h-1800 and g.grid[0][5])
    lawn,g,p,zs=fed(new,'big_wave_beach','bananalauncher',zombies=[(0,4)],run=1.5); ok('Banana Launcher: four bananas, and then it has to load',lost(zs)==[4800] and p.timer>150)
