"""Livre 7 · la chambre 101 (24 à 28) : une cave carrelée, sous une seule lampe. Tuyaux, sangles pendues au mur, cadran et levier (celui des séances d'O'Brien dans le roman), aération, bonde au sol.
Tout reste dans le noir autour du rond de lumière : l'œil va d'abord à la cage et à son ombre."""
from commun import *
from affiche import _f
from volume import *
def _r(x, y, w, h): return f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z'
def tuyau(d, e, dec=(0, -1)):
    """Un tuyau rond : trois tons, un reflet."""
    return tr(d, '#04090b', e+9)+tr(d, '#0f444b', e)+g(f'translate({dec[0]*e*.18:.1f} {dec[1]*e*.18:.1f})', tr(d, '#1b6a70', e*.45)+g(f'translate({dec[0]*e*.10:.1f} {dec[1]*e*.10:.1f})', tr(d, '#4fb9b8', max(2, e*.10))))
def _mur():
    r = random.Random(101); s = ''; c = 72                      # le carrelage : joints, carreaux plus sombres, carreaux tombés
    for _ in range(70): i, j = r.randrange(-12, 27), r.randrange(-14, 13); s += p(_r(i*c, 950-(j+1)*c+0, c, c), r.choice(['#071518', TC]), op=round(r.uniform(.05, .13), 3))
    d = ''.join(f'M{i*c} -1200V950' for i in range(-14, 30))+''.join(f'M-1000 {950-j*c}H2100' for j in range(0, 30)); s += tr(d, '#0c363b', 3.2, .62)+g('translate(2.4 2.4)', tr(d, TC, 1.2, .16))
    for i, j in ((3, 10), (13, 7), (12, 1), (-3, 5), (17, 4)):      # le ciment nu
        x, y = i*c, 950-(j+1)*c; P = [(x+4, y+3), (x+c-5, y+6), (x+c-2, y+c-9), (x+c*.55, y+c-3), (x+6, y+c-6)]; s += p(poly(P), '#0a2b30')+tr(poly(P), '#071518', 3)+tr(f'M{x+12} {y+22}l18 9l-6 16M{x+44} {y+14}l8 14', '#134b51', 3)
    for x, y, l in ((214, 96, 250), (706, 76, 170), (846, 118, 330), (402, 76, 120)): s += p(f'M{x-7} {y}h14l-3 {l*.6:.0f}l-3 {l*.4:.0f}l-4 {-l*.5:.0f}Z', '#0a2b30', op=.42)      # coulures sous les tuyaux
    for x, y in ((60, 250), (965, 170), (905, 705)): s += tr(f'M{x} {y}l26 40l-14 32l30 44l-8 24', '#071518', 3.5)
    return s
MUR = _mur()
def mur101(t):
    """À poser sur le rond de lumière, sous l'ombre des bêtes."""
    s = MUR+p(_r(-1000, 878, 3100, 72), '#0a2b30', op=.55)+p(_r(-1000, 872, 3100, 7), '#071518')+p(_r(-1000, 880, 3100, 3), TF, op=.8)      # la plinthe
    return s
def murdevant(t):
    """Ce qui est accroché au mur, hors du rond de lumière."""
    s = tuyau('M-1000 58H2100', 34)+tuyau('M-1000 108H846Q872 108 872 134V-400', 15)+tuyau('M62 58V950', 26, (-1, 0))
    for x in (-300, 214, 540, 706, 1240): s += p(_r(x-9, 34, 18, 52), '#04090b')+p(_r(x-9, 34, 5, 52), '#2a9a9c')
    for y in (250, 640, 860): s += p(_r(40, y, 44, 16), '#04090b')+p(_r(40, y, 44, 4), '#2a9a9c')
    s += el(62, 452, 40, 40, '#04090b')+tr(rond_(62, 452, 34), '#1b6a70', 9)+''.join(tr(f'M62 452L{62+33*math.cos(a):.1f} {452+33*math.sin(a):.1f}', '#1b6a70', 7) for a in (.3, 1.87, 3.44, 5.01))+el(62, 452, 9, 9, '#4fb9b8')      # la vanne
    u = (t*.62) % 1; s += el(872-26, round(126+820*max(0, u-.35)**2/.4225, 1), 3.4, 6.5, PA, op=.8 if u > .35 else round(u/.35*.8, 2))        # une goutte
    # l'aération
    s += p(_r(914, 146, 150, 104), '#04090b')+tr(_r(914, 146, 150, 104), '#134b51', 6)+''.join(p(f'M926 {164+i*17}h126l-7 7h-112Z', '#134b51') for i in range(5))+''.join(el(x, y, 3.5, 3.5, '#4fb9b8') for x in (922, 1056) for y in (154, 242))
    # les sangles : deux lanières de cuir et leur boucle, pendues à un rail
    s += p(_r(104, 574, 128, 12), '#04090b')+p(_r(104, 574, 128, 3), '#2a9a9c')
    for i, (x, l) in enumerate(((132, 236), (172, 176), (208, 214))):
        a = 5*math.sin(1.1*t+i); s += tr(f'M{x} 580Q{x+a*.4:.1f} {580+l*.5:.0f} {x+a:.1f} {580+l}', '#04090b', 17)+tr(f'M{x-3} 584Q{x-3+a*.4:.1f} {580+l*.5:.0f} {x-3+a:.1f} {576+l}', '#134b51', 4)+tr(_r(x+a-13, 580+l-34, 26, 22), '#4fb9b8', 4)+tr(f'M{x+a:.1f} {580+l-34}v22', '#4fb9b8', 3)
    # le cadran et son levier, le câble qui descend
    s += tr('M1000 802C1000 880 950 890 960 950', '#04090b', 11)+p(_r(926, 548, 142, 256), '#04090b')+p(_r(932, 552, 130, 246), '#0d3a40')+p(_r(932, 552, 130, 5), '#2a9a9c')+''.join(el(x, y, 4, 4, '#4fb9b8') for x in (942, 1052) for y in (566, 786))
    s += el(997, 632, 53, 53, '#04090b')+el(997, 632, 46, 46, '#b9d6d2')+''.join(tr('M%.1f %.1fL%.1f %.1f' % (997+math.cos(b)*(30 if i % 5 else 25), 632+math.sin(b)*(30 if i % 5 else 25), 997+math.cos(b)*40, 632+math.sin(b)*40), '#0a2b30', 2 if i % 5 else 4) for i in range(11) for b in [math.radians(150+24*i)])
    b = math.radians(150+240*(.70+.025*math.sin(2.1*t)+.012*math.sin(19*t))); s += tr(f'M997 632L{997+36*math.cos(b):.1f} {632+36*math.sin(b):.1f}', NO, 5)+el(997, 632, 7, 7, NO)
    s += p(_r(985, 704, 24, 78), '#04090b')+tr('M997 762L1018 716', '#4fb9b8', 7)+el(1020, 712, 10, 10, PA)+el(951, 720, 6, 6, TC)+el(951, 742, 6, 6, '#134b51')+el(951, 764, 6, 6, '#134b51')
    return s
def rond_(x, y, r): return f'M{x-r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z'
def sol101():
    """Le sol carrelé, mouillé, et sa bonde."""
    X = lambda x, y: 540+(x-540)*(1+(y-966)/534*2); s = p(_r(-2500, 960, 6000, 4000), '#0c363b')+p(poly([(X(180, 966), 966), (X(900, 966), 966), (X(900, 1500), 1500), (X(180, 1500), 1500)]), '#114047')
    Y = [966, 1000, 1042, 1096, 1166, 1258, 1380, 1540]; r = random.Random(7)
    for y0, y1 in zip(Y, Y[1:]):
        for i in range(-9, 10):
            if r.random() < .30: s += p(poly([(X(540+i*110, y0), y0), (X(650+i*110, y0), y0), (X(650+i*110, y1), y1), (X(540+i*110, y1), y1)]), r.choice(['#0a2b30', '#154c53', '#0e3a40']))
        s += tr(f'M-2500 {y0}H3500', '#082a2e', 4)
    s += ''.join(tr(f'M{540+i*110} 966L{540+i*330} 1500', '#082a2e', 4) for i in range(-9, 10))+p(_r(-2500, 950, 6000, 16), '#071518')
    s += p(poly(lissage([(300, 1190), (420, 1150), (600, 1160), (760, 1200), (720, 1262), (560, 1290), (380, 1262)], 8)), '#1b6a70', op=.55)+p(poly(lissage([(470, 1178), (590, 1172), (650, 1190), (560, 1202)], 6)), TC, op=.35)
    return s+el(540, 1226, 74, 24, '#04090b')+tr('M466 1226a74 24 0 1 0 148 0a74 24 0 1 0 -148 0', '#2a9a9c', 4)+''.join(tr(f'M{540+x} {1226-k}V{1226+k}', '#1b6a70', 6) for x, k in ((-50, 13), (-25, 18), (0, 20), (25, 18), (50, 13)))


def surtable(cam):
    """Sur la table : le drap qui couvrait la cage, plié ; une sangle qui pend du bord."""
    s = ''; y = -.030
    for i, (a, b, c) in enumerate((('#8fbdba', '#1f7f84', 0), ('#a9d2ce', '#2a9a9c', .012), ('#c4e2de', '#4fa9a8', .004))): s += boite(cam, .43+c, y+i*.022, -.26+c, .665-c, y+(i+1)*.022-.003, .06, a, b, '#17656a', '#17656a')
    s += cam.fil([(.47, y+.066, -.24), (.50, y+.067, -.10), (.48, y+.067, .04)], '#7fb5b2', .005)+cam.fil([(.60, y+.066, -.23), (.58, y+.067, -.05)], '#7fb5b2', .004)
    x = -.56; s += cam.face([(x-.018, y+.002, -.10), (x+.018, y+.002, -.10), (x+.018, y+.002, -.42), (x-.018, y+.002, -.42)], '#04090b')+cam.face([(x-.018, y+.002, -.425), (x+.018, y+.002, -.425), (x+.016, y-.24, -.43), (x-.016, y-.24, -.43)], '#04090b')
    return s+cam.fil([(x-.012, y, -.43), (x-.011, y-.22, -.435)], '#1b6a70', .004)+''.join(cam.fil(P, '#4fb9b8', .006) for P in ([(x-.026, y-.17, -.436), (x+.026, y-.17, -.436), (x+.026, y-.21, -.436), (x-.026, y-.21, -.436), (x-.026, y-.17, -.436)],))
