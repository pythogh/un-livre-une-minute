"""Germinal en jaune, plans 15 à 18 : quatre points de vue, aucun soldat aligné de face.
   15 les fers se croisent · 16 vu du ciel · 17 les ombres des fusils · 18 au ras de la neige. python3 …/fusillade.py [numéros]"""
from debut import *


def dune(cr, bas, ton, r, soleil=1, clair=None, grain=260, amp=1.):
    """Une nappe de neige : un bord doux, à peine plus clair, et une surface grattée par le vent. Pas de crête blanche : cela ferait des vagues."""
    X = list(range(-20, 1111, 10)); C = [(x, cr(x)) for x in X]; m = poly(C+[(1110, bas), (-20, bas)]); s = p(m, ton); o = p(poly(C+[(x, cr(x)+(16+9*math.sin(x/160))*amp) for x in X[::-1]]), clair or teinte(ton, N[1], .13))
    for _ in range(grain):
        x = r.uniform(-20, 1100); d = r.random()**1.2*(bas-cr(x)); y = cr(x)+6+d; l = r.uniform(16, 70)*amp*(.6+d/260); k = r.random()
        o += S([(x, y, 1), (x+l*.35, y-2.4*amp), (x+l, y+1, 1), (x+l*.5, y+3*amp)], teinte(ton, N[0] if k < .5 else NUIT, r.uniform(.05, .16)), n=3)
    for _ in range(grain): x = r.uniform(-20, 1100); y = cr(x)+4+r.random()**1.3*(bas-cr(x)); q = r.uniform(.9, 2.2)*amp; o += el(round(x, 1), round(y, 1), round(q, 1), round(q*.7, 1), teinte(ton, N[0], r.uniform(.15, .5)))
    return s+clip(m, o)
# ------------------------------------------------------------ 15 · les fers se croisent
def baionnette(L, w, c1, c2, c3):
    """Le bout d'un fusil : le canon, la bague, la lame à trois faces. La pointe est en (0, 0), le fusil descend."""
    return p(poly([(0, 0), (w*.30, L*.30), (w*.36, L*.92), (0, L)]), c1)+p(poly([(0, 0), (-w*.30, L*.30), (-w*.36, L*.92), (0, L)]), c2)+p(poly([(0, L*.05), (w*.07, L*.34), (w*.07, L*.88), (-w*.07, L*.88), (-w*.07, L*.34)]), c3)+p(poly([(-w*.62, L*.90), (w*.62, L*.92), (w*.58, L*1.02), (-w*.60, L*1.01)]), NUIT)+trait([(-w*.60, L*.91), (w*.60, L*.93)], w*.10, w*.10, c1) \
        +p(poly([(-w*.40, L), (w*.40, L), (w*.52, 1900), (-w*.52, 1900)]), NUIT)+trait([(w*.24, L*1.03), (w*.32, 1900)], w*.12, w*.14, c3)+p(poly([(-w*.60, L*1.26), (w*.60, L*1.27), (w*.62, L*1.33), (-w*.62, L*1.32)]), teinte(NUIT, c1, .3))
def fer(q, w, cl, r):
    """Le haut d'un outil de mineur : pic, pelle, rivelaine ou barre. Tête en (0, 0), le manche descend."""
    m = trait([(0, -w*.4), (r.uniform(-3, 3), 500), (0, 1900)], w*.92, w*1.2, J[10])+trait([(-w*.26, w), (-w*.26, 1900)], w*.16, w*.2, cl)+''.join(trait([(r.uniform(-.2, .3)*w, y), (r.uniform(-.2, .3)*w, y+r.uniform(60, 190))], 2.4, 1, J[8]) for y in range(60, 900, 70))
    if q == 'pic': T_ = [(-w*7.4, w*2.3, 1), (-w*4.6, -w*.1), (-w*1.4, -w*1.15), (w*1.4, -w*1.15), (w*4.4, -w*.2), (w*6.6, w*1.7, 1), (w*4.0, w*.55), (w*1.2, w*.5), (-w*1.2, w*.5), (-w*4.2, w*.75)]; return m+S(T_, NUIT)+trait(courbe([(-w*7.2, w*2.1), (-w*4.6, 0), (-w*1.4, -w*1.02), (w*1.4, -w*1.02), (w*4.4, -w*.08), (w*6.4, w*1.6)], 7), w*.10, w*.22, cl)+S([(-w*.9, -w*1.2), (w*.9, -w*1.2), (w*.8, w*.7), (-w*.8, w*.7)], J[9])
    if q == 'pelle': return g(f'translate(0 {-w*3.4})', m)+S([(-w*2.0, w*.8), (-w*2.2, -w*2.4), (-w*1.3, -w*4.6), (0, -w*5.5), (w*1.3, -w*4.6), (w*2.2, -w*2.4), (w*2.0, w*.8), (w*.6, w*1.2), (-w*.6, w*1.2)], NUIT)+trait(courbe([(-w*2.0, w*.6), (-w*2.1, -w*2.4), (-w*1.2, -w*4.5), (0, -w*5.3), (w*1.1, -w*4.7)], 7), w*.2, w*.12, cl)+trait([(0, -w*3.8), (0, w*.9)], w*.2, w*.5, J[8])
    return m+p(poly([(-w*.5, 0), (-w*.2, -w*2.6), (w*.5, -w*2.9), (w*.46, 0)]), NUIT)+trait([(-w*.4, 0), (-w*.12, -w*2.5)], w*.16, w*.12, cl)
def p15():
    """À gauche, les outils et les lampes ; à droite, les baïonnettes. Aucun visage. Entre les pointes, un vide, et la mine toute petite. Pour animer : les deux masses se rapprochent, la neige passe entre elles."""
    r = random.Random(15); s = fond('#10181d')+halo(500, 900, (900, 730, 590, 460, 340, 235), ('#172128', '#232d2f', '#373e33', '#57592f', '#86833a', '#b5af42'), 5, .98)+halo(500, 900, (150, 96), (J[2], J[1]), 6)
    for _ in range(150):                                                     # le ciel gratté, en éventail autour du jour
        a = r.uniform(math.pi*1.02, math.pi*1.98); d = r.uniform(270, 1000); l = r.uniform(24, 110); u, v = math.cos(a), math.sin(a)*.98; s += trait([(500+u*d, 900+v*d), (500+u*(d+l), 900+v*(d+l))], r.uniform(2, 6), .8, lum(max(1.4, min(9, d/105+r.choice((-1.1, 1.0))))), .55)
    M.ton('jaune'); z = .30; s += g(f'translate({500-540*z:.1f} {978-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False))
    s += dune(lambda x: 976+9*math.sin(x/130), 1420, N[4], r, amp=.7)+dune(lambda x: 1090+12*math.sin(x/290+1), 1420, teinte(N[4], N[5], .6), r)
    # la troupe : froide, serrée, toutes les lames du même côté mais jamais au même pas
    for n, w, c, pas in ((9, 19, (N[4], N[6], N[5]), 1.), (7, 27, (N[3], N[6], N[4]), 1.), (6, 38, (N[1], N[5], N[3]), 1.)):
        for i in range(n):
            u = (i+r.uniform(-.28, .28))/(n-1); X = mix(600, 1130, u)+(38-w)*2.2; Y = mix(470, 150, u)+(38-w)*-3+r.uniform(-70, 60); s += g(f'translate({X:.0f} {Y:.0f}) rotate({-25+u*9+r.uniform(-4.5, 4.5):.1f})', baionnette(w*r.uniform(9, 11), w, *c))
    # les mineurs : du fer, du bois, des lampes, tout de travers
    P_L = []; K = ['pic', 'pelle', 'barre', 'pic', 'pic', 'pelle', 'pic']
    for n, w, cl in ((7, 13, J[5]), (6, 19, J[4]), (5, 28, J[2])):
        for i in range(n):
            u = (i+r.uniform(-.25, .25))/(n-1); X = mix(400, -40, u)-(28-w)*2.4; Y = mix(520, 210, u)-(28-w)*5+r.uniform(-90, 90); q = K[(i*3+n) % 7]; a = 21-u*10+r.uniform(-15, 15); s += g(f'translate({X:.0f} {Y:.0f}) rotate({a:.1f})', fer(q, w, cl, r))
            if q == 'pic' and w > 13 and -20 < X < 420: c_, d_ = math.cos(math.radians(a)), math.sin(math.radians(a)); hx, hy = X+w*4.6*c_, Y+w*4.6*d_; e = w/21; P_L.append((hx, hy, e))
    for x, y, e in P_L: s += trait([(x, y), (x-3*e, y+66*e)], 5*e, 5*e, NUIT)+g('', halo(x, y+118*e, (120*e, 84*e, 54*e), (J[4], J[3], J[2]), int(x)), .34)+lampe(x-3*e, y+84*e, e*1.25, False)       # chaque lampe pend au fer d'un pic
    # la neige du premier plan les tient
    s += dune(lambda x: 1262+10*math.sin(x/190), 1420, '#17222a', r)
    return s+M.flocons(80, 15, c=N[1])


# ------------------------------------------------------------ 16 · vu du ciel
def p16():
    """Vu du ciel, au lever du jour. En haut, la cour de la mine et un mince arc de soldats ; en bas, la foule qui monte comme une marée. Les ombres longues donnent le relief. Pour animer : la marée avance, l'arc ne bouge pas, les briques passent avec leur ombre."""
    r = random.Random(160); s = fond(N[4]); lx, ly = -.62, .78                    # la direction des ombres
    bruit = lambda x, y: math.sin(x/97+y/160)+.6*math.sin(x/43-y/71+2)+.5*math.sin((x+y)/31)
    for i in range(420):                                                     # la neige, en plaques soufflées
        x, y = r.uniform(-60, 1140), r.uniform(-40, 1400); a = r.uniform(30, 120); s += S(galet(x, y, a, a*r.uniform(.24, .5), r, .24, 9), teinte(N[4], (N[2], N[5], N[6])[r.choice((0, 0, 1, 1, 2))], r.uniform(.12, .42)), .75, n=4)
    ombre = lambda pts, h, c=NUIT, op=.55: p(poly([q for q in pts]+[(x+lx*h, y+ly*h) for x, y in pts[::-1]]), c, op=op)
    # la mine : des toits sous la neige, la tour, la cheminée couchée en ombre
    def toit(x, y, l, h, a, H_):
        R_ = lambda u, v: (x+u*math.cos(a)-v*math.sin(a), y+u*math.sin(a)+v*math.cos(a)); A = [R_(-l, -h), R_(l, -h), R_(l, h), R_(-l, h)]; B = [(u+lx*H_, v+ly*H_) for u, v in A]
        o = G_(unary_union([Polygon(A), Polygon(B)]).convex_hull, NUIT, .62)+p(poly(A), J[10])+p(poly([R_(-l+5, -h+5), R_(l-5, -h+5), R_(l-3, 0), R_(-l+3, 0)]), N[2])+p(poly([R_(-l+3, 3), R_(l-3, 3), R_(l-5, h-5), R_(-l+5, h-5)]), N[5])
        for _ in range(int(l/3)): u = r.uniform(-l+8, l-20); v = r.uniform(-h+8, -4); q = r.uniform(8, 30); o += trait([R_(u, v), R_(min(l-6, u+q), v)], 3, 1, teinte(N[2], N[0] if r.random() < .5 else N[4], .5))
        return o+trait([R_(-l+3, 1), R_(l-3, 1)], 5, 5, J[10])+''.join(p(poly([R_(u-6, h+1), R_(u+6, h+1), R_(u+10, h+17), R_(u-10, h+17)]), J[2], op=.75) for u in range(int(-l+20), int(l-10), 34))
    s += toit(250, 74, 180, 70, .10, 90)+toit(846, 60, 200, 66, -.13, 90)+toit(540, 128, 118, 84, .02, 130)
    s += p(poly([(700, 214), (724, 200), (724+lx*420, 200+ly*420), (712+lx*420, 214+ly*420)]), NUIT, op=.5)+el(712, 206, 26, 25, NUIT)+el(709, 203, 18, 17, J[7])+el(712, 206, 10, 9, NUIT)
    T0 = [(540+lx*a, 116+ly*a) for a in (0, 330)]; s += trait(T0, 30, 14, NUIT, .5)+g(f'translate({540+lx*360:.0f} {116+ly*360:.0f}) rotate(38)', el(0, 0, 66, 40, 'none', NUIT, 11)+''.join(tr(f'M0 0L{62*math.cos(a):.0f} {37*math.sin(a):.0f}', NUIT, 4) for a in [i*math.tau/8 for i in range(8)]), .5)
    s += p(poly([(516, 60), (564, 60), (570, 176), (510, 176)]), NUIT)+tr('M514 66L566 172M566 66L514 172', J[7], 6)+trait([(490, 116), (590, 116)], 17, 17, NUIT)+trait([(490, 112), (590, 112)], 4, 4, J[4])
    for a in (0, 26): s += trait(courbe([(520+a, 222), (500+a*1.1, 420), (380+a*1.2, 700), (330+a*1.3, 1000), (400+a*1.5, 1420)], 9), 4, 6, NUIT, .7)
    def deux(x, y, a, k, corps, tete, cl, fusil=False, h=1.):
        """Quelqu'un vu du dessus, tourné vers a, avec son ombre longue."""
        c, d = math.cos(a), math.sin(a); L = 40*k*h; o = S([(x-6*k, y), (x+lx*L*.5-7*k*ly, y+ly*L*.5+4*k*lx), (x+lx*L-4*k, y+ly*L), (x+lx*L*1.12, y+ly*L*1.12), (x+lx*L+4*k, y+ly*L), (x+lx*L*.5+7*k*ly, y+ly*L*.5-4*k*lx), (x+6*k, y)], NUIT, .56, n=3)
        if fusil: o += trait([(x+lx*L*.2+5*k, y+ly*L*.2), (x+lx*L*1.65+5*k, y+ly*L*1.65)], 2.4*k, .8*k, NUIT, .6)
        o += g(f'translate({x:.1f} {y:.1f}) rotate({math.degrees(a)+90:.0f}) scale({k:.2f})', S([(-11, 1), (-9, -4), (0, -5.4), (9, -4), (11, 1), (8, 5), (0, 6), (-8, 5)], corps, n=4)+(p(poly([(6, 5), (8.6, 5), (8.2, -20), (6.6, -20)]), NUIT)+p(poly([(6.8, -20), (8, -20), (7.4, -31)]), N[1]) if fusil else '')+S(galet(0, .4, 5.4, 5.6, r, .08, 7), tete, n=4)+S([(-4, -1.6), (0, -4.6), (4, -1.6), (0, -2.4)], cl, n=3))
        return o
    # l'arc des soldats, un seul rang
    A = []
    for i in range(27): u = i/13-1; A.append((540+u*400+r.uniform(-5, 5), 520-190*u*u+r.uniform(-4, 4), math.pi/2-u*.62))
    for x, y, a in sorted(A, key=lambda q: q[1]): s += deux(x, y, a+r.uniform(-.16, .16), 1.42, N[7], N[4], N[1], True, 1.5)
    # la marée : dense au cœur, déchirée au bord ; chacun va à son pas
    F = []; tries = 0
    front = lambda x: 806+46*math.sin(x/118+.6)+30*math.sin(x/47)+18*math.sin(x/23+2)-70*math.exp(-((x-560)/150)**2)
    cases = {}
    while tries < 26000 and len(F) < 1750:
        tries += 1; x, y = r.uniform(-20, 1100), r.uniform(690, 1400); d = y-front(x)
        if d < -46 or (d < 40 and r.random() > (d+50)/110) or bruit(x, y) < -1.25+min(0, (120-d)/300): continue
        c = (int(x//15), int(y//15)); 
        if any((x-u)**2+(y-v)**2 < 205 for i in (-1, 0, 1) for j in (-1, 0, 1) for u, v in cases.get((c[0]+i, c[1]+j), ())): continue
        cases.setdefault(c, []).append((x, y)); F.append((x, y))
    H_ = []; 
    for x, y in F:
        if r.random() < .085: H_.append((x, y))
    s += ''.join(S(galet(x, y+4, 62, 52, r, .14, 9), J[5], .16, n=4) for x, y in H_)
    for x, y in sorted(F, key=lambda q: q[1]):
        a = math.atan2(300-y, 540-x)+r.uniform(-.45, .45); d = min([math.hypot(x-u, y-v) for u, v in H_] or [200]); t = 3.0+d/17; f = r.random(); s += deux(x, y, a, r.uniform(.92, 1.12), J[9] if f < .6 else J[8], lum(min(8, t+1.6)), lum(min(8.6, t)), False, r.uniform(.6, .85))
    for x, y in H_: s += el(round(x+8), round(y-5), 15, 14, J[3], op=.42)+el(round(x+8), round(y-5), 7.4, 7, J[1])+el(round(x+8), round(y-5), 3.4, 3.2, '#fffef0')
    # les briques, en l'air : leur ombre est loin d'elles
    for i in range(22):
        x = r.uniform(170, 900); y = r.uniform(600, 800); h = r.uniform(30, 130); a = r.uniform(0, 180); e = .42+h/420; s += g(f'translate({x+lx*h:.0f} {y+ly*h:.0f}) rotate({a:.0f}) scale({e:.2f})', S([(-20, -10), (20, -10), (20, 10), (-20, 10)], NUIT, .42, n=3))+brique16(x, y, a, e)
    return s+nuit(540, 700, op=.20)
def brique16(x, y, a, e): return g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({e:.2f})', p('M-24 -11H18V11H-24Z', J[7])+p('M-24 -11L-16 -19H26L18 -11Z', J[2])+p('M18 -11L26 -19V3L18 11Z', NUIT))


# ------------------------------------------------------------ 17 · les canons s'abaissent
def jet_(x, y, a, L, r, c, op=1.):
    """Le souffle d'un fusil : une langue de fumée, longue, déchirée au bout. Part de (x, y) vers la gauche."""
    P_ = [(0, -7, 1), (-L*.18, -L*.05), (-L*.40, -L*.12), (-L*.56, -L*.09), (-L*.78, -L*.17), (-L*1.02, -L*.10, 1), (-L*.84, -L*.06), (-L*1.10, L*.00, 1), (-L*.82, L*.03), (-L*.98, L*.11, 1), (-L*.66, L*.09), (-L*.44, L*.12), (-L*.20, L*.05), (0, 7, 1)]
    return g(f'translate({x:.0f} {y:.0f}) rotate({a:.1f})', S([(u*r.uniform(.94, 1.06), v*r.uniform(.8, 1.2), *w) for u, v, *w in P_], c, op, n=6))
def p17():
    """Même face-à-face qu'au 15, une seconde plus tard : les canons se sont abaissés, les coups partent. À gauche, une lampe tombe, les outils basculent. Pour animer : l'éclair, la fumée qui s'étire, la lampe qui tourne en tombant."""
    r = random.Random(171); s = fond('#0e1519')+halo(560, 640, (900, 720, 560, 420, 300, 190), ('#131c22', '#1b272e', '#293841', '#3b4d57', '#5c7079', '#8fa1a5'), 5, .92)
    for _ in range(210):                                                    # tout file de droite à gauche
        x, y = r.uniform(-100, 1000), r.uniform(-20, 1380); d = math.hypot(x-560, y-640); l = r.uniform(50, 260); q = (y-640)*.18/400*l; s += trait([(x, y+q), (x+l, y)], r.uniform(1.5, 7), .8, teinte(N[1], NUIT, max(.05, min(.92, d/760+r.choice((-.14, .12))))), .5)
    s += dune(lambda x: 1120+10*math.sin(x/230), 1420, teinte(N[4], N[5], .6), r)
    # les outils basculent, vus par le bas
    for X, Y, a, q, w, cl in ((170, 250, -34, 'pelle', 15, J[4]), (330, 170, -9, 'barre', 14, J[5]), (60, 520, -58, 'pic', 19, J[3]), (250, 640, -28, 'pic', 25, J[2])): s += g(f'translate({X} {Y}) rotate({a})', fer(q, w, cl, r))
    # les fusils : trois plans de profondeur, chacun son angle, chacun son instant
    F_ = [(700, 236, 8, 15, 0), (742, 408, 4, 18, 1), (690, 566, 1, 23, 2), (752, 726, -3, 27, 2), (672, 884, -6, 30, 2), (770, 1054, -10, 25, 1)]
    for x, y, a, w, q in F_:
        c = ((N[4], N[6], N[5]), (N[3], N[6], N[4]), (N[1], N[5], N[3]))[q]; L = w*9
        s += g(f'translate({x-L*.92:.0f} {y+(L*.92)*math.sin(math.radians(-a)):.0f}) rotate({a-90:.1f})', baionnette(L, w, *c))
    for i, (x, y, a, w, q) in enumerate(F_):
        k = w/24*r.uniform(.85, 1.2)*(1.25 if i in (2, 4) else 1); x += 6; s += jet_(x+10, y-w*.3, a+4, 620*k, r, N[4], .62)+jet_(x+10, y-w*.3, a-3, 500*k, r, N[3], .70)+jet_(x+10, y-w*.3, a+1, 370*k, r, N[2], .82)+jet_(x+8, y-w*.3, a, 230*k, r, N[0], .92)+jet_(x+6, y-w*.3, a, 120*k, r, '#ffffff')
        s += p(poly([(x+(40 if j % 2 == 0 else 15)*k*r.uniform(.6, 1.2)*math.cos(j*math.pi/9+.2), y-w*.3+(40 if j % 2 == 0 else 15)*k*r.uniform(.6, 1.2)*math.sin(j*math.pi/9+.2)) for j in range(18)]), '#ffffff')
    # la lampe tombe ; le verre part en éclats
    s += g('', halo(196, 936, (250, 176, 112), (J[4], J[3], J[2]), 7), .34)+g('translate(226 1050) rotate(-38)', g('scale(.92)', lanterne(1, False)))
    for _ in range(34): a = r.uniform(-2.7, .5); d = r.uniform(120, 330); q = r.uniform(5, 17); x, y = 180+d*math.cos(a), 930+d*math.sin(a); s += p(poly([(x, y), (x+q*r.uniform(.5, 1.3), y+q*r.uniform(-.6, .6)), (x+q*r.uniform(-.2, .7), y+q*r.uniform(.6, 1.5))]), r.choice((J[0], J[1], J[2], N[0])))
    s += dune(lambda x: 1286+8*math.sin(x/170), 1420, '#17222a', r)
    return s+nuit(520, 690, op=.18)


# ------------------------------------------------------------ 18 · au ras de la neige
QUATORZE_ = [(300, 1200, 1.0, -21), (846, 1052, .62, 17), (530, 1010, .52, 26), (66, 900, .37, 14), (972, 876, .32, 9), (352, 846, .28, -14), (706, 824, .24, 34), (196, 800, .21, -33), (500, 780, .18, 12), (878, 776, .17, -24), (62, 758, .15, 20), (630, 748, .135, -12), (1022, 742, .125, 28), (398, 732, .11, -28)]
def lanterne(k, mort=True):
    """Une lampe de mineur, avec du volume : cuivre, verre fendu, toile du tamis. Debout, base en (0, 0), 300 de haut."""
    c1, c2, c3 = (N[2], N[4], N[6]) if mort else (J[1], J[3], J[6]); v = ('#33454e', '#1c2930') if mort else (J[1], J[3]); o = ''
    o += tr('M-42 -262Q-46 -346 0 -352Q46 -346 42 -262', NUIT, 13)+tr('M-46 -276Q-48 -340 -8 -353', c2, 4)
    o += S([(-60, -204, 1), (-52, -250), (-30, -276), (0, -282), (30, -276), (52, -250), (60, -204, 1)], NUIT)+S([(-50, -210, 1), (-43, -248), (-24, -268), (-8, -270), (-16, -240), (-20, -210, 1)], c2)
    o += p('M-62 -210H62V-190H-62Z', c3)+p('M-62 -210H-14V-190H-62Z', c1)+p('M-54 -190H54V-78H-54Z', v[1])+p('M-54 -190H-8V-78H-54Z', v[0], op=.8)+S([(-46, -184), (-34, -184), (-36, -90), (-46, -88)], N[1] if mort else J[0], .7)
    if mort: o += tr('M10 -190L-6 -160L18 -136L2 -108L14 -78M-6 -160L-30 -150M18 -136L46 -128', N[1], 3.4)+p('M18 -136L46 -128L54 -150V-104L30 -100Z', NUIT)+trait([(0, -80), (0, -104)], 8, 4, NUIT)
    o += ''.join(p(f'M{x-5} -192H{x+5}V-76H{x-5}Z', NUIT)+tr(f'M{x-3} -190V-78', c2, 2.6) for x in (-52, -18, 18, 52))
    return o+S([(-64, -80, 1), (64, -80, 1), (70, -20), (62, 0, 1), (-62, 0, 1), (-70, -20)], NUIT)+S([(-56, -72, 1), (-12, -72, 1), (-14, -8, 1), (-54, -8, 1), (-61, -24)], c2)+trait([(-60, -74), (58, -74)], 6, 5, c1)+tr('M-58 -44H56', c3, 4)+''.join(el(x, -58, 4, 4, c1) for x in (-44, -22, 0))
def p18():
    """Au ras du sol. Une lampe de mineur couchée dans la neige, le verre fendu ; derrière, treize autres, de plus en plus loin. Pour animer : la dernière mèche s'éteint, la fumée monte, la neige commence à les couvrir."""
    M.ton('jaune'); r = random.Random(18); hz = 690; s = fond('#0f171c')+halo(540, 700, (820, 640, 480, 330, 200), ('#141e23', '#1e2a2e', '#2e3832', '#4c5034', '#77763a'), 6, .56)
    for _ in range(120): x = r.uniform(-40, 1080); y = r.uniform(20, 640); l = r.uniform(40, 190); s += trait(courbe([(x, y), (x+l*.5, y-r.uniform(2, 9)), (x+l, y)], 3), r.uniform(2, 7), .8, teinte('#182329', N[4] if r.random() < .6 else NUIT, r.uniform(.12, .4)), .7)
    z = .26; s += g(f'translate({560-540*z:.1f} {hz+4-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False))
    for i, (y, c) in enumerate(((694, N[4]), (770, teinte(N[4], N[5], .35)), (900, teinte(N[4], N[5], .75)), (1080, teinte(N[5], N[6], .35)))): s += dune(lambda x, y=y, i=i: y+(3+i*4)*math.sin(x/(260+i*60)+i*1.9), 1420, c, r, grain=170+i*30, amp=.4+i*.24)
    pas = []
    for q in range(13):                                                      # des pas qui fuient, dans tous les sens
        x = r.uniform(60, 1020); y = r.uniform(1300, 1390) if q < 7 else r.uniform(900, 1100); vx = r.uniform(-34, 34); k = 0
        while y > 716 and k < 40: e = (y-660)/540; pas.append((x+(13 if k % 2 else -13)*e, y, e, vx)); x += vx*e; y -= 58*e; k += 1
    for x, y, e, vx in pas: s += g(f'translate({x:.0f} {y:.0f}) rotate({vx*.9:.0f}) scale({e:.2f} {e*.72:.2f})', S([(-9, 17), (-11, -4), (-7, -22), (0, -27), (7, -22), (11, -4), (9, 17), (0, 22)], '#18242b', .62, n=4)+trait(courbe([(-11, 2), (-8, 19), (0, 25), (8, 19), (11, 2)], 4), 4, 3, N[3], .5))
    for x, v, k, a in sorted(QUATORZE_, key=lambda q: q[1]):
        vive = k == .62; e = k*1.16
        if vive: s += g('', halo(x, v-30*k, (400*k, 280*k, 170*k), (J[4], J[3], J[2]), 5, .46), .46)
        else: s += S(galet(x+70*k, v+6*k, 190*k, 30*k, r, .08, 10), NUIT, .42)
        s += g(f'translate({x} {v+34*e:.1f}) rotate({a}) scale({e:.3f})', lanterne(e, not vive))
        s += S([(x-200*k, v+40*k), (x-120*k, v+6*k), (x-50*k, v-8*k), (x+10*k, v+8*k), (x+64*k, v-4*k), (x+140*k, v+12*k), (x+214*k, v+42*k), (x+90*k, v+60*k), (x-90*k, v+62*k)], teinte(N[4], N[5], min(1, k*1.1)) if not vive else J[3])+trait(courbe([(x-150*k, v+16*k), (x-50*k, v-7*k), (x+10*k, v+9*k), (x+64*k, v-3*k), (x+150*k, v+15*k)], 6), 5*k+.6, 4*k+.6, N[2] if not vive else J[0])
        if not vive:                                                         # le dernier souffle de fumée
            X, Y = x+math.sin(math.radians(a))*318*e, v-math.cos(math.radians(a))*300*e; H_ = 420*k+26; s += p(poly(lissage([(X, Y, 1), (X+18*k, Y-H_*.2), (X-26*k, Y-H_*.42), (X+30*k, Y-H_*.66), (X-6*k, Y-H_*.84), (X+34*k, Y-H_, 1), (X+20*k, Y-H_*.84), (X+62*k, Y-H_*.66), (X+4*k, Y-H_*.42), (X+44*k, Y-H_*.2), (X+14*k, Y, 1)], 7)), N[2], op=.40)
    return s+M.flocons(150, 22, c=N[1])


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (15, 16, 17, 18)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
