"""Germinal, planches 1 à 5 : la plaine, la foule, les quatorze lampes, la salle des lampes, la cage. Images fixes.
   python3 livres/12-zola-germinal/affiche/acte1.py [numéros]  →  out/germinal/pNN.jpg"""
from commun import *
from pathlib import Path

HZ = 742                                                          # l'horizon de la plaine


def ciel(feu=0):
    c = ['#15141a', '#1b151b', '#23171b', '#2f191b', '#42201c'] if not feu else ['#1a151b', '#25171b', '#361a1b', '#4e201c', '#6e2a1f']
    s = fond(K1)+lueur(540, 610, (760, 590, 440, 310, 205), c, .80, 3)
    r = random.Random(5)
    for x, y, l, e, k in [(180, 150, 330, 24, K2), (820, 95, 420, 28, K2), (560, 250, 520, 26, '#1f181d'), (120, 330, 330, 18, '#24191d'), (960, 345, 300, 20, '#24191d'), (330, 420, 260, 13, '#33191c'), (800, 440, 230, 12, '#33191c')]:
        s += p(poly(lissage([(x-l, y, 1), (x-l*.4, y-e*.8), (x+l*.1, y-e), (x+l*.55, y-e*.5), (x+l, y+4, 1), (x+l*.4, y+e*.45), (x-l*.3, y+e*.35)], 8)), k)
    for _ in range(46):                                           # le vent, en traits couchés
        y = r.uniform(40, 700); x = r.uniform(-60, 1040); l = r.uniform(50, 190); s += tr(f'M{x:.0f} {y:.0f}h{l:.0f}', r.choice([K3, K3, '#3a2024' if abs(x-540) < 420 and y > 280 else K3]), r.uniform(2, 3.4), .75)
    return s


def voreux():
    """La mine, tapie derrière le terri : la cheminée dressée comme une corne, le beffroi, les toits bas."""
    n, d = K0, '#17131a'; s = ''
    s += p('M764 760V500L800 470H838V452H872V470H905L930 500V760Z', n)                                # bâtiment du beffroi
    s += tr('M802 470L842 322M902 470L862 322M812 430H892M822 392H882M832 352H872M812 430L882 392M892 430L822 392M822 392L872 352M882 392L832 352', n, 8)
    s += p('M824 322H880V308H824Z', n)+el(852, 292, 31, 31, 'none', n, 8)+tr('M852 262V322M822 292H882M831 271L873 313M873 271L831 313', n, 4)
    s += tr('M852 262L1010 560', n, 4)
    s += p('M956 760L966 338H1000L1012 760Z', n)+p('M961 338H1005V324H961Z', n)
    s += p('M930 760V590L972 566L1016 590L1058 566L1100 590V760Z', n)+p('M700 760V640L764 612V760Z', n)
    for x, y, w, h in [(790, 520, 14, 22), (818, 520, 14, 22), (876, 520, 14, 22), (904, 520, 14, 22), (946, 622, 18, 14), (1030, 622, 18, 14)]: s += p(f'M{x} {y}h{w}v{h}h{-w}Z', R3 if x in (818, 946) else R2)
    # la fumée part couchée
    s += p(poly(lissage([(968, 324, 1), (985, 280), (1030, 262), (1100, 238, 1), (1100, 300, 1), (1040, 304), (1008, 318), (1000, 324, 1)], 8)), K3)
    # au loin, à gauche : le village des mineurs, noyé
    for i in range(13): x = 20+i*21; s += p(f'M{x} 748v-20l9 -11l9 11v20Z', '#1a141a')
    return s


def terri():
    s = p(poly(lissage([(70, 770, 1), (200, 716), (300, 664), (352, 650), (540, 646), (728, 650), (782, 666), (880, 718), (1010, 770, 1)], 8)), K0)
    r = random.Random(8)
    for _ in range(90):                                           # les blocs accrochent un peu de feu
        x = r.uniform(230, 850); h = 652+max(0, abs(x-540)-190)*.34; y = h+r.uniform(3, 74)*(1-abs(x-540)/520); k = 1-abs(y-650)/110
        s += p(f'M{x:.0f} {y:.0f}l{r.uniform(8, 20):.0f} {-r.uniform(2, 7):.0f}l{r.uniform(3, 9):.0f} {r.uniform(5, 9):.0f}Z', R2 if k > .72 and min(abs(x-q) for q in (390, 540, 690)) < 60 else R1 if k > .3 else R0)
    return s


def plaine(feu=0):
    """Les sillons filent vers les feux ; la route est au milieu, défoncée, avec ses flaques."""
    s = p(f'M-10 {HZ}H1100V1400H-10Z', K1); F = (540, HZ-26)
    pts = lambda u, y: 540+u*(y-F[1])
    for i in range(-26, 27):
        if i % 2: continue
        u0, u1 = i*.17, (i+1)*.17
        for y0, y1, c in ((HZ, 800, '#2a171a' if abs(i) < 14 else K2), (800, 900, '#231619' if abs(i) < 9 else K2), (900, 1060, K2), (1060, 1400, '#1a1a20')): s += p(poly([(pts(u0, y0), y0), (pts(u1, y0), y0), (pts(u1, y1), y1), (pts(u0, y1), y1)]), c)
    r = random.Random(12)
    for _ in range(420):                                          # mottes et chaumes, plus gros vers nous
        y = HZ+8+(r.random()**1.7)*640; k = (y-HZ)/640; x = r.uniform(-20, 1100)
        if abs(x-540) < .40*(y-F[1])+8: continue
        l = 6+34*k; s += tr(f'M{x:.0f} {y:.0f}q{l*.5:.0f} {-l*.35:.0f} {l:.0f} {-l*.12:.0f}', R2 if k < .22 and abs(x-540) < 330 else R1 if k < .34 else K3, 1.6+3*k)
    u = .335; bandes = [(HZ-2, 772, R3), (772, 812, '#74281d'), (812, 868, R2), (868, 946, '#46191a'), (946, 1060, '#33181b'), (1060, 1200, '#272028'), (1200, 1400, K3)]
    for y0, y1, c in bandes: s += p(poly([(pts(-u, y0), y0), (pts(u, y0), y0), (pts(u, y1), y1), (pts(-u, y1), y1)]), c)
    for a in (-.19, .19):                                         # les ornières
        s += p(poly([(pts(a-.025, 760), 760), (pts(a+.025, 760), 760), (pts(a+.035, 1400), 1400), (pts(a-.035, 1400), 1400)]), K1, op=.75)
    for sg, y, w in [(1, 806, 13), (-1, 846, 17), (1, 884, 22), (-1, 958, 28), (1, 1034, 34), (-1, 1108, 44), (1, 1212, 58), (-1, 1300, 66)]:
        x = pts(sg*.19, y); h = w*.20; k = (y-HZ)/600                # des flaques dans les ornières : elles ne renvoient qu'un éclat de feu
        s += p(irreg(x, y, w*1.25, h*1.5, int(y), k=.09), teinte('#3a3440', K4, k))+p(irreg(x, y-h*.25, w*.95, h*.8, int(y)+1, k=.1), teinte('#544a55', K5, k))
        for i, (dx, l) in enumerate(((-.30, .30), (.12, .42), (.42, .2))): s += p(irreg(x+w*dx, y-h*(.5-.45*i), w*l*.62, max(1.6, h*.16), int(y)+i, k=.1), (R5, R6, R5)[i])      # l'eau est grise ; seul le feu y brille
    for _ in range(260):                                          # l'herbe du bord, couchée par le vent
        y = HZ+20+(r.random()**1.4)*620; k = (y-HZ)/620; sg = r.choice((-1, 1)); x = 540+sg*(u*(y-F[1])+r.uniform(-4, 26*k+6)); l = 8+46*k
        s += tr(f'M{x:.0f} {y+4:.0f}q{l*.18:.0f} {-l*.7:.0f} {l*.85:.0f} {-l*.78:.0f}', r.choice([K1, K1, K3, '#3a2024' if k < .5 else K4]), 1.6+2.4*k)
    return s


def feux(e=.92): return ''.join(brasier(x, y, e, v) for (x, y), v in ((A, 1.), (B, 1.15), (C, .9)))


def p1():
    s = ciel()+voreux()+terri()+feux()+plaine()
    so = 1000; t = 212                                            # il marche vers eux ; son ombre vient jusqu'à nous
    s += p(poly(lissage([(530, so-3, 1), (518, so+120), (497, so+235), (492, so+330), (508, so+372), (540, so+384), (572, so+372), (588, so+330), (583, so+235), (562, so+120), (550, so-3, 1)], 8)), K0, op=.86)
    return s+etienne(540, so, t, cycle=.12, m=1, filet=R4)


def p2():
    s = ciel(1)+voreux()+terri()+feux(1.)+plaine()
    so = 1000
    s += p(poly(lissage([(530, so-3, 1), (518, so+120), (497, so+235), (492, so+330), (508, so+372), (540, so+384), (572, so+372), (588, so+330), (583, so+235), (562, so+120), (550, so-3, 1)], 8)), K0, op=.86)
    s += etienne(540, so, 212, cycle=.12, m=1, filet=R4)
    r = random.Random(21); z = 268; k = 0                         # rang après rang ; un couloir de lumière reste derrière lui
    while z < 700:
        t = .80*z; pas = t*.245; vide = 40+.12*z; q = min(1, (z-268)/400)
        nv = teinte('#27151a', K0, min(1, q*1.25)); fl = teinte(R4, '#74281d', q); x = 540-pas*24+(k % 2)*pas*.5; rang = []
        while x < 1140+t*.2:
            if x > -60-t*.2:
                u = x+r.uniform(-.07, .07)*t; d = abs(u-540)
                if d > vide+t*.12: rang.append((u, r.uniform(-.03, .03)*t, r.uniform(.92, 1.06)))
            x += pas
        r.shuffle(rang)
        for u, dy, h in rang:
            o = r.choice(['pic', 'barre', 'pelle']+[None]*9) if z < 560 else None
            s += g(f'translate({u:.1f} {HZ+z+dy:.1f})', dos(r, t*h, nv, fl if abs(u-540) < 400 else teinte(fl, K4, .5), 2+2*q, o))
        z *= 1.105; k += 1
    return s


# ------------------------------------------------------------ la salle des lampes
MUR = (232, 250, 848, 880)                                        # le mur du fond ; le regard file vers la lampe du milieu
FX, FY = 540, 560
def coin(x, y, k): return FX+(x-FX)*k, FY+(y-FY)*k               # k = 1 au mur du fond, plus grand vers nous


def salle(clair=0):
    x0, y0, x1, y1 = MUR; K = 2.6; s = fond(K0)
    q = lambda a, b, k0, k1: poly([coin(*a, k0), coin(*b, k0), coin(*b, k1), coin(*a, k1)])
    lum = [R2, '#46191a', '#33161a', '#24151a', '#19141a', K1, K0] if not clair else ['#74281d', R2, '#4b1c1b', '#38181b', '#29161a', '#1e151a', K1]
    pas = [1, 1.13, 1.29, 1.48, 1.72, 2.02, 2.4, 3.2]
    for i in range(7):                                            # murs, plafond, sol : la lumière baisse en venant vers nous
        a, b = pas[i], pas[i+1]; c = lum[i]
        s += p(q((x0, y0), (x0, y1), a, b), teinte(c, K0, .30))+p(q((x1, y0), (x1, y1), a, b), teinte(c, K0, .30))+p(q((x0, y0), (x1, y0), a, b), teinte(c, K0, .62))
        for j in range(8):                                        # dalles de fonte
            u0, u1 = x0+(x1-x0)*j/8, x0+(x1-x0)*(j+1)/8; s += p(poly([coin(u0, y1, a), coin(u1, y1, a), coin(u1, y1, b), coin(u0, y1, b)]), teinte(c, R4 if abs(j-3.5) < 2 and i < 4 else K0, .10+.12*((i+j) % 2)), K0, 3)
        X0, Y0 = coin(x0, y0, b); X1, _ = coin(x1, y0, b); e = 13*b
        s += p(poly([(X0-9, Y0), (X1+9, Y0), (X1+9, Y0+e), (X0-9, Y0+e)]), K0)                        # poutres
        s += p(poly([(X0-5*b, Y0), (X0+6*b, Y0), (X0+6*b, coin(x0, y1, b)[1]), (X0-5*b, coin(x0, y1, b)[1])]), K0)+p(poly([(X1-6*b, Y0), (X1+5*b, Y0), (X1+5*b, coin(x1, y1, b)[1]), (X1-6*b, coin(x1, y1, b)[1])]), K0)
    s += p(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), '#2b171a' if not clair else '#46191a')
    return s


COLS = [240+75*i for i in range(9)]; RANGS = [300, 440, 580, 720, 850]
QUATORZE = [(x, 440) for x in (390, 465, 540, 615, 690)]+[(x, 580) for x in (390, 465, 540, 615, 690)]+[(x, 720) for x in (390, 465, 615, 690)]


def rateliers(pleine=()):
    """Barres et crochets. pleine : les (colonne, rang) du mur du fond qui portent une lampe."""
    s = ''
    if pleine:
        X, Y = 540, 575; s += lueur(X, Y, (330, 262, 190), ('#3f1a1b', '#5a1f1b', '#7a2a1e'), .92, 4) if len(pleine) < 20 else ''
    for y in RANGS:
        s += p(f'M{MUR[0]} {y-66}H{MUR[2]}v7H{MUR[0]}Z', K0)
        for x in COLS: s += tr(f'M{x} {y-60}v9q0 8 7 8', K0 if (x, y) in pleine else K6 if len(pleine) < 20 else K4, 3.4)+p(f'M{x-8} {y-84}h16v11h-16Z', K4)
    return s


def cotes(allumees):
    """Les râteliers des deux murs, en fuite ; crochets nus, ou une lampe à chacun."""
    s = ''; L = []
    for sg, X in ((-1, MUR[0]), (1, MUR[2])):
        for y in RANGS:
            a, b = coin(X, y-66, 1.0), coin(X, y-66, 2.9); a2, b2 = coin(X, y-59, 1.0), coin(X, y-59, 2.9); s += p(poly([a, b, b2, a2]), K0)
            k = 1.085
            while k < 2.6:
                x_, y_ = coin(X, y, k); L.append((k, sg, x_-sg*10*k, y_)); k *= 1.098
    for k, sg, x, y in sorted(L):
        if allumees:
            h = 84*k*.92; f = max(0, min(1, (k-1.1)/1.35))
            s += tr(f'M{x+sg*8*k:.1f} {y-60*k:.1f}L{x:.1f} {y-52*k:.1f}', K0, 3*k)+g(f'translate({x:.1f} {y:.1f}) scale({.62+.12*f:.2f} 1)', lampe(0, 0, h, True, 30*k))
        else: s += tr(f'M{x+sg*8*k:.1f} {y-60*k:.1f}v{8*k:.1f}q0 {8*k:.1f} {-sg*7*k:.1f} {7*k:.1f}', K5 if k < 1.5 else K4 if k < 1.95 else K3, 3.2*k)
    return s


def p3():
    s = salle()+cotes(False)+rateliers(QUATORZE)
    for x, y in QUATORZE: s += lampe(x, y, 88, True, 47)
    r = random.Random(6)
    for x in (390, 465, 540, 615, 690):                           # leurs reflets, brisés sur la fonte
        for i, dy in enumerate((902, 922, 946, 974, 1008, 1052)):
            k = (dy-FY)/(880-FY); w = (17, 13, 18, 12, 15, 9)[i]*r.uniform(.6, 1.25)*k; s += p(irreg(540+(x-540)*k+r.uniform(-7, 7), dy, w, 3.6*k, i+x, k=.12), (R5, R4, R4, R3, R3, R2)[i])
    return s


def p4():
    s = salle(1)+cotes(True)+rateliers([(x, y) for x in COLS for y in RANGS])
    for y in RANGS:
        for x in COLS:
            if (x, y) != B: s += lampe(x, y, 88, True, 38)
    s += p(poly(lissage([(404, 962, 1), (380, 1090), (346, 1240), (322, 1400, 1), (492, 1400, 1), (482, 1240), (464, 1090), (450, 962, 1)], 8)), K0, op=.82)
    s += el(*B, 74, 78, R3, op=.30)+el(*B, 49, 52, R4, op=.34)                    # la lueur passe derrière lui
    s += etienne(428, 968, 500, filet=R4, larg=5, cote=1, paquet=True, bras_leve=(30.5, -122.5))
    return s+lampe(*B, 88, True)


# ------------------------------------------------------------ la cage
def roche():
    """Les couches de la terre, taillées à facettes. La lampe n'en éclaire qu'un rond."""
    from scipy.spatial import Delaunay
    r = random.Random(33); s = fond(K0); P_ = []
    pente = lambda x: .20*(x-540)+16*math.sin(x/170)
    rangs = []; y = -330
    while y < 1720: rangs.append(y); y += r.choice([44, 62, 88, 118, 74])
    for j, y in enumerate(rangs):
        x = -120+r.uniform(0, 60)
        while x < 1220: P_.append((x, y+pente(x)+r.uniform(-7, 7), j)); x += r.uniform(52, 118)
    a = np.array([q[:2] for q in P_]); T = Delaunay(a).simplices
    houille = {j: r.random() < .42 for j in range(len(rangs))}
    tons = [R4, '#b53b26', R3, '#74281d', R2, '#42191a', '#2e161a', '#201418', '#17131a', K1]
    for t in T:
        q = a[t]; m = q.mean(0); j = min(P_[i][2] for i in t); d = math.hypot(m[0]-540, (m[1]-600)*.92); n = (q[1]-q[0])[0]*(q[2]-q[0])[1]
        k = d/68+r.uniform(-.9, .9)+(1.7 if houille[j] else 0); i = int(max(0, min(9, k)))
        c = tons[i]
        if i >= 8 and r.random() < .30: c = K2 if houille[j] else K3
        if i == 9 and r.random() < .10: c = K4
        s += p(poly(q), c, c, 1.2)
    for j, y in enumerate(rangs):                                 # le joint entre deux couches
        L = [(q[0], q[1]) for q in P_ if q[2] == j]
        if houille[j] != houille.get(j-1): s += fil(L, K0, 6)
    return s


def p5():
    s = roche(); x0, x1, y0, y1 = 322, 758, 392, 842
    # le puits : un couloir noir, ses guides, ses moises
    bord = lambda sg: [(540+sg*(262+12*math.sin(i*1.9+sg)+7*math.sin(i*4.1)), -20+i*58) for i in range(26)]
    s += p(poly(bord(-1)+bord(1)[::-1]), K0)
    s += lueur(540, 590, (330, 262, 196), ('#1f1217', '#2d1519', '#421a1b'), 1.12, 9)
    for y in range(-60, 1440, 176): s += p(f'M282 {y}H798v15H282Z', '#241418' if 260 < y < 960 else K2)+p(f'M282 {y+15}H798v5H282Z', K0)
    for x in (300, 762): s += p(f'M{x} -10h18V1400h-18Z', K3)+p(f'M{x+(18 if x < 540 else -7)} 330h7V900h-7Z', R3)
    # les câbles
    for dx in (-7, 7): s += tr(f'M{540+dx} -10V322', K5, 5)
    s += tr(f'M540 318L{x0+30} {y0-6}M540 318L{x1-30} {y0-6}', K5, 7)+el(540, 316, 13, 13, K5)
    # la cage : toit, fond, montants
    s += p(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', '#4b1c1b')+p(irreg(540, 590, 196, 208, 7), '#74281d')+p(irreg(540, 588, 128, 140, 8), R3)
    r = random.Random(4)
    # derrière : quatre hommes ; devant : Étienne et deux autres, la lampe entre eux
    for x, h in ((398, 372), (478, 356), (602, 362), (684, 376)): s += g(f'translate({x} {y1-4})', dos(r, h, '#2a1418', R3, 4, genre=r.choice('cbn')))
    for x, h, k in ((372, 384, 'b'), (712, 378, 'c')): s += g(f'translate({x} {y1})', dos(random.Random(h), h, K0, R4, 4.5, genre=k))
    s += el(*B, 74, 78, R3, op=.30)+el(*B, 49, 52, R4, op=.34)
    s += etienne(450, y1, 392, filet=R4, larg=5, cote=1, paquet=False, bras_leve=(31.5, -112))+g(f'translate(626 {y1})', dos(random.Random(18), 362, K0, R4, 4.5, genre='b'))
    s += lampe(*B, 88, True)
    for x in (x0, x1-14): s += p(f'M{x} {y0}h14V{y1}h-14Z', K0)+p(f'M{x+(14 if x < 540 else -4)} {y0+8}h4V{y1-6}h-4Z', R4)
    s += p(f'M{x0-14} {y0-14}H{x1+14}v22H{x0-14}Z', K0)+p(f'M{x0-4} {y0+8}H{x1+4}v5H{x0-4}Z', R4)+p(f'M{x0-14} {y1-4}H{x1+14}v26H{x0-14}Z', K0)+p(f'M{x0} {y1-8}H{x1}v5H{x0}Z', R4)
    for y in (742, 792): s += p(f'M{x0} {y}H{x1}v7H{x0}Z', K0)+p(f'M{x0+14} {y-3}H{x1-14}v3H{x0+14}Z', R3)
    return s


if __name__ == '__main__':
    out = Path('out/germinal'); out.mkdir(parents=True, exist_ok=True)
    for n in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else range(1, 6)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95); print('planche', n)
