from simulation.pieces import Dinosaur
from simulation.elements.dinosaurs import PLACES, USES, charm
def check(ok,Lawn,levels):
    def new(kind,row=2,charmed=False):
        lawn=Lawn('jurassic_marsh',elements={'dinosaurs':[]}); g=lawn.game; d=Dinosaur(kind,row,PLACES[kind],PLACES[kind],USES[kind]); g.dinosaurs=[d]
        if charmed: charm(d)
        return lawn,g,d
    lawn,g,d=new('raptor'); z,o=lawn.add('basic',2,7.5),lawn.add('basic',1,7.5); lawn.run(1.5); ok('a raptor kicks a zombie 4 tiles on, in its own row',z.x<3.8 and o.x>7 and d.uses==4)
    lawn,g,d=new('raptor',charmed=True); z=lawn.add('basic',2,7.5); lawn.run(1); ok('and off the lawn when it is charmed',z not in g.zombies)
    lawn,g,d=new('stegosaurus'); a=[lawn.add('basic',2,7.8) for _ in range(3)]; lawn.run(3.5); ok('a Stegosaurus flings three zombies to columns 4 to 7',all(z.x<6.5 for z in a) and d.uses==2)
    lawn,g,d=new('stegosaurus',charmed=True); z,y=lawn.add('basic',2,7.5),lawn.add('buckethead',1,7.5); h=y.health; lawn.run(3); ok('charmed it does 200 to the ones around',h-y.health==200)
    lawn,g,d=new('pterodactyl'); p=lawn.put(2,2,'wallnut'); z=lawn.add('basic',2,8.0); lawn.run(4); ok('a Pterodactyl carries a zombie behind the plants',z.x<1 and z.backward); lawn.run(14); ok('who eats his way back',p.health<4000 and z.x>1 and z.eating)
    lawn,g,d=new('pterodactyl'); i=lawn.add('jurassic_imp',2,8); lawn.run(1); ok('but no imps',i.flight is None)
    lawn,g,d=new('pterodactyl',charmed=True); a,b=lawn.add('basic',2,6.5),lawn.add('basic',2,3); lawn.run(4); ok('charmed it takes the one closest to the house first',b not in g.zombies)
    lawn,g,d=new('t_rex'); z,o=lawn.add('basic',2,8),lawn.add('basic',1,8); v=g.speed_of(z); lawn.run(.2); ok('a T. Rex makes the zombies of its row run',g.speed_of(z)==2*v and g.speed_of(o)==v and d.leaving); lawn.put(2,6,'wallnut'); lawn.run(6); ok('until they meet a plant',z.eating and not z.hurried)
    lawn,g,d=new('t_rex',charmed=True); [setattr(lawn.add('basic',2,8),'stunned',999) for _ in range(7)]; lawn.run(12); ok('charmed it eats five',len(g.zombies)==2)
    lawn,g,d=new('ankylosaurus'); p,q=lawn.put(2,4,'wallnut'),lawn.put(2,3,'peashooter'); z=lawn.add('basic',2,7.5); lawn.run(1); ok('an Ankylosaurus knocks a zombie into the plants, which go back a tile',(p.col,q.col)==(3,2) and z.x<5.1)
    lawn,g,d=new('ankylosaurus'); p=lawn.put(2,0,'wallnut'); z=lawn.add('basic',2,7.5); lawn.run(1); ok('and off the lawn at the edge',p not in g.plants)
    lawn,g,d=new('raptor'); lawn.run(29); a=d.leaving; lawn.run(5); ok('they leave after 30 seconds without anything to do',not a and not g.dinosaurs)
    lawn,g,d=new('raptor'); n=g.plant_names.index('perfumeshroom'); g.sun=999; ok('Perfume-shroom only goes into the row of a dinosaur',g.fits(2,0,n) and not g.fits(1,0,n)); g.place(2,0,n); ok('and charms it at once',d.charmed and not g.grid[2][0] and not g.fits(2,0,n))
    made=[l['dinosaurs'] for l in levels['jurassic_marsh'] if 'dinosaurs' in l]; n=[len(m) for m in made]; ok(f'levels have 4 to 13 of them, {sum(n)/len(n):.1f} on average',min(n)>=4 and max(n)<=13)
