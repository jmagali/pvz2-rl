def check(ok,Lawn,levels):
    lawn=Lawn('lost_city',elements={'gold_tiles':[[2,3],[1,4]]}); g=lawn.game; lawn.put(2,3,'wallnut'); lawn.put(2,4,'wallnut'); lawn.run(.2); ok('a plant on one gives 50 sun at once',g.sun==9999+50); lawn.run(20); ok('and again after 20 seconds',g.sun==9999+100)
    n=[len(l['gold_tiles']) for l in levels['lost_city'] if 'gold_tiles' in l]; ok(f'levels have 3 to 13 of them, {sum(n)/len(n):.1f} on average',min(n)==3 and max(n)==13)
