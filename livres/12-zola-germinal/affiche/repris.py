"""Germinal en jaune, plans repris : 21, 26 à 31, 40. Une idée par image, un objet qu'on reconnaît tout de suite. python3 livres/12-zola-germinal/affiche/repris.py [numéros] → out/germinal-jaune"""
from germinal import *


# ------------------------------------------------------------ 21 · la colère
def corps(tete, bras=(), pas=0., r=None):
    """Quelqu'un debout, sans bras : on ajoute seulement ceux qu'il faut. bras : (côté, angle épaule, angle coude, longueur). Pieds à +164. pas : l'écart des jambes."""
    L = [tete, membre([(0, 5, 5), (0, 16, 6)]), forme([(-6, 10), (-15, 14), (-20, 24), (-19, 48), (-18, 74), (-22, 116, 1), (22, 116, 1), (18, 74), (19, 48), (20, 24), (15, 14), (6, 10)])]
    for sg in (-1, 1): x = sg*(9+pas); L += [membre([(sg*9, 110, 7.4), (sg*(9+pas*.5), 138, 6), (x, 158, 5)]), forme([(x-6, 153), (x-7-(sg < 0)*3, 165, 1), (x+7+(sg > 0)*3, 165, 1), (x+6, 153)])]
    for sg, a, b, l in bras: L.append(bras_((sg*15, 25), a, b, l, l, (6.6, 5.4, 4.2)))
    return fondu(unary_union(L), .6)
POING = [(-4.6, 7), (-7.4, 3), (-8.4, -4), (-6.4, -8.6), (-1, -9.8), (4.6, -9), (7.6, -6), (7.4, 1), (4.6, 7)]
def furieux(r, k, x, y, sg, geste):
    """Quelqu'un de dos qui se jette en avant, vers le côté sg : le dos penché, la tête rentrée, le poing serré ou un bâton. D'un seul morceau."""
    T_, C_ = de_dos_(r.choice(GENRES[:7]), r); L = [C_, translate(rotate(T_, sg*r.uniform(10, 22), origin=(0, 8)), sg*r.uniform(3, 8), r.uniform(3, 7))]
    def bras(c, a1, a2, baton=None):                                          # c : épaule ; angles : 0 bas, 90 droite, 180 haut
        P0 = (c*19, 27); q = lambda P, a, l: (P[0]+l*math.sin(math.radians(a)), P[1]+l*math.cos(math.radians(a))); P1 = q(P0, a1, 31); P2 = q(P1, a2, 32); L.append(membre([(*P0, 9), (*P1, 7), (*P2, 5)])); L.append(translate(rotate(forme(POING), 180-a2, origin=(0, 0)), *q(P2, a2, 5)))
        if baton is not None: h = q(P2, a2, 4); a, b = q(h, baton, -14), q(h, baton, 56); L.append(LineString([a, b]).buffer(2.4))
    if geste == 'poing': bras(sg, sg*r.uniform(112, 138), sg*r.uniform(140, 164))
    if geste == 'arme': bras(-sg, -sg*r.uniform(118, 138), sg*r.uniform(158, 176), sg*r.uniform(96, 134))
    if geste == 'deux': bras(sg, sg*r.uniform(108, 128), sg*r.uniform(148, 170)); bras(-sg, -sg*r.uniform(140, 158), sg*r.uniform(160, 178))
    return translate(scale(rotate(fondu(unary_union(L), .5), sg*r.uniform(9, 17), origin=(0, 130)), k, k, origin=(0, 0)), x, y)
def p21():
    """Le mur du plan 11. Toute la foule se jette vers lui : dos penchés, poings serrés, bâtons ; leurs ombres énormes se referment au-dessus de sa tête. Lui se protège. Pour animer : chaque silhouette est d'un seul morceau et donne des coups vers le centre ; les ombres avancent par à-coups et le rond de lumière rétrécit."""
    r = random.Random(215); s = fond(NUIT)+briques(-20, -10, 1100, 900, lambda x, y: 1.5+math.hypot((x-540)*1.05, (y-640)*.78)/112, 31, h=34, l=82); o = ''
    for op, L in ((.42, ((236, 452, 3.0, 1, 'poing'), (850, 440, 3.0, -1, 'arme'), (20, 400, 3.0, 1, 'deux'), (1070, 392, 3.0, -1, 'poing'))), (.86, ((96, 660, 4.1, 1, 'poing'), (990, 664, 4.1, -1, 'poing')))):
        U = unary_union([furieux(r, k, x, y, sg, g_) for x, y, k, sg, g_ in L]); o += G_(U.buffer(7), NUIT, op*.3)+G_(U, NUIT, op)
    s += clip('M-20 -20H1100V884H-20Z', o)+p('M-20 884H1100V1400H-20Z', J[9])+trait([(-20, 884), (1100, 884)], 5, 5, J[4])+S(galet(540, 903, 170, 22, r, .06, 14), J[6])+S(galet(540, 900, 100, 13, r, .06, 14), J[4])
    F = place(orateur((128, 206), (-128, -206)), 540, 893, 1.0); s += el(540, 894, 28, 4, NUIT, op=.6)+G_(F, NUIT)+lisere(F, 0, -2, J[2])
    for i, (y, k, n) in enumerate(((1030, 1.2, 9), (1106, 1.62, 7), (1210, 2.2, 5), (1330, 2.9, 4))):
        for j in sorted(range(n), key=lambda j: -abs(j-(n-1)/2)):
            x = 540+(j-(n-1)/2)*1180/n+r.uniform(-16, 16); sg = 1 if x < 540 else -1; H = furieux(r, k*r.uniform(.94, 1.06), x, y+r.uniform(-14, 14)+abs(x-540)*.03, sg, r.choice(('poing', 'poing', 'poing', 'deux', 'arme')))
            s += G_(H.buffer(2+k), '#1b2422')+G_(H, NUIT)+lisere(H, sg*(1.2+k*1.1), -1.2-k*.9, lum(1.2+abs(x-540)/260+i*.5))
    return s+nuit(540, 640)+poussiere(30, 200, 120, 880, 860, 5)


# ------------------------------------------------------------ 26 · trois ombres sur la neige
def p26():
    """La route sous la neige, vue du ciel, le soleil au ras du sol. Eux ne sont que trois points ; ce sont leurs ombres qui jouent la scène : deux qui marchent, un homme au chapeau, le bras tendu, qui leur barre le passage. Pour animer : les deux ombres avancent, le bras se lève (un seul pivot), elles s'arrêtent."""
    r = random.Random(263); s = fond(N[4])+halo(560, 900, (980, 760, 560), (teinte(N[4], J[5], .22), teinte(N[4], J[4], .34), teinte(N[3], J[3], .36)), 8, .72)
    for _ in range(330): x, y = r.uniform(-60, 1140), r.uniform(-40, 1400); a = r.uniform(30, 130); s += S(galet(x, y, a, a*r.uniform(.14, .30), r, .24, 9), (N[2], N[5], N[6])[r.choice((0, 1, 1, 2))], r.uniform(.06, .22), n=4)
    f = lambda x: 1010-.05*(x-540)+12*math.sin(x/170)                        # la route : elle traverse l'image, creusée d'ornières
    X = list(range(-30, 1121, 12)); s += p(poly([(x, f(x)-74+5*math.sin(x/23)) for x in X]+[(x, f(x)+84+6*math.sin(x/31)) for x in X[::-1]]), J[8], op=.78)
    for d in (-34, 38): s += p(poly([(x, f(x)+d-9+3*math.sin(x/17)) for x in X]+[(x, f(x)+d+9+3*math.sin(x/13)) for x in X[::-1]]), NUIT, op=.5)+trait([(x, f(x)+d+11) for x in X], 3, 3, N[2], .6)
    for d, c in ((-78, N[2]), (88, N[1])): s += ''.join(S(galet(x+r.uniform(-9, 9), f(x)+d+r.uniform(-6, 6), r.uniform(16, 40), r.uniform(5, 11), r, .2, 8), c, .75, n=4) for x in range(-20, 1110, 26))
    for i in range(26): x = -20+i*13; s += el(round(x), round(f(x)+(8 if i % 2 else -8)), 5, 3, NUIT, op=.6)+(el(round(x*.82), round(f(x)+(30 if i % 2 else 18)), 4, 2.6, NUIT, op=.6))
    for x, y, h in ((60, 420, 190), (1010, 300, 230), (930, 1290, 170), (150, 1330, 150)): s += g('', arbre(x, y, h*.05, y-h, NUIT, NUIT, int(x), 1, 7), .5)+S(galet(x, y+2, 11, 7, r, .2, 8), NUIT)+el(x-2, y-1, 5, 3, N[1])
    # les ombres : debout dans l'image, immenses, un peu couchées, élargies vers le haut
    def ombre(P, x, t, inc=.10):
        e = t/185; y = f(x); q = lambda a, b: (x+e*a*(1+(165-b)/900)+(165-b)*e*inc, y-(165-b)*e); return Polygon([q(*c) for c in P.exterior.coords]).buffer(0)
    E, C, A = 330, 118, 800; te = lambda g_: rotate(tete_(g_), 6, origin=(0, 8))
    P1 = corps(te('casquette'), ((-1, -14, 6, 26), (1, 12, 26, 26)), 9); P2 = corps(te('bonnet'), ((-1, -12, 8, 26), (1, 10, 24, 26)), 8); P3 = corps(feutre(), ((-1, -88, -94, 29), (1, 10, -4, 27)), 6)
    lam = [translate(box(-7, 0, 7, 18), *q) for q in ((34, 78), (32, 76))]; P1, P2 = unary_union([P1, lam[0], LineString([(30, 72), (34, 80)]).buffer(2)]), unary_union([P2, lam[1], LineString([(28, 70), (32, 78)]).buffer(2)])
    for P, x, t in ((P2, C, 560), (P1, E, 640), (P3, A, 760)): O = ombre(P if P.geom_type == 'Polygon' else max(P.geoms, key=lambda q: q.area), x, t); s += G_(O.buffer(5), NUIT, .30)+G_(O, NUIT, .88)
    # eux, vus du dessus : une casquette, deux épaules, une lampe
    for x, k, c, a in ((C, 2.0, J[2], 90), (E, 2.2, J[8], 90), (A, 2.4, NUIT, -90)):
        y = f(x)+4; q = lambda G: translate(rotate(scale(G, k, k, origin=(0, 0)), a, origin=(0, 0)), x, y)
        if x != A: s += g('', halo(x+30, y+12, (74, 50, 28), (J[4], J[3], J[1]), int(x)), .55)
        B, T_ = q(forme([(-14, 0), (-11, -6), (0, -7), (11, -6), (14, 0), (11, 6), (0, 7), (-11, 6)])), q(forme([(0, -7), (5, -5.6), (6.4, 0), (5, 5.6), (0, 6.6), (-5, 5.6), (-6.4, 0), (-5, -5.6)]).union(forme([(-10, 0), (-7, -7), (0, -9.6), (7, -7), (10, 0), (7, 7), (0, 9.6), (-7, 7)]) if x == A else Point(0, -4).buffer(3.4)))
        s += G_(B, NUIT)+lisere(B, 0, 3, J[1])+G_(T_, c)+lisere(T_, 0, 3, J[0] if x != A else J[1])
        if x == A: s += G_(unary_union([membre([(x-4, y+26, 8), (x-40, y+22, 6.6), (x-74, y+18, 5)])]), NUIT)+trait([(x-10, y+33), (x-72, y+23)], 3, 2, J[1])
        else: s += el(x+30, y+12, 7, 7, NUIT)+el(x+30, y+12, 4, 4, J[0])
    return s+nuit(500, 760, op=.22)


# ------------------------------------------------------------ 27 · le drapeau noir
def p27():
    """Tout en haut du terril, un homme tout petit. Son drapeau noir couvre le soleil. Pour animer : le drapeau claque au vent, il grandit et finit par manger toute la lumière."""
    M.ton('jaune'); r = random.Random(272); b = 1010; s = M.ciel(r=0, bas=b)+M.disque(540, 500, 300)+pays2(b+2, 27)+p(f'M-20 {b}H1100V1400H-20Z', N[6])
    A = courbe([(-60, 1262), (120, 1150), (280, 1030), (400, 930), (480, 880), (540, 866), (610, 884), (700, 946), (830, 1050), (980, 1164), (1140, 1270)], 12)
    def cr(x):
        for (a, c), (d, e) in zip(A, A[1:]):
            if a <= x <= d: return c+(e-c)*(x-a)/(d-a)
        return 1270
    bord = [(x, cr(x)+2.4*math.sin(x/9)+2*math.sin(x/4.1)) for x in range(-50, 1131, 5)]; masse = poly([(-60, 1420)]+bord+[(1140, 1420)]); o = ''
    for _ in range(3400):
        x = r.uniform(-40, 1110); d = r.random()**1.35*520; y = cr(x)+4+d; a = r.uniform(2, 5)+d/80
        if y < 1390:
            t = 4.4+d/95+abs(x-540)/260+r.uniform(-1.3, 1.5)
            if t < 9.4: q = galet(x, y, a, a*.68, r, .3, 5); o += p(poly(q), lum(t))+(p(poly([(x+(u-x)*.6-a*.1, y+(v-y)*.55-a*.18) for u, v in q]), lum(t-1.3)) if a > 5 else '')
    s += p(masse, NUIT)+clip(masse, o)
    # le drapeau : une hampe qui penche, une grande étoffe déchirée
    hx = lambda y: 566-(y-866)*-.10; ha, hb = (584, 860), (470, 150); s += trait([ha, hb], 13, 9, NUIT)+S(galet(467, 140, 9, 12, r, .05, 8), NUIT)
    m = lambda u: (ha[0]+(hb[0]-ha[0])*u, ha[1]+(hb[1]-ha[1])*u); n = 40; a, z = m(.985), m(.46)
    haut = [(a[0]+u*560, a[1]-26*math.sin(u*7.2)*(.35+u)+u*36) for u in [i/n for i in range(n+1)]]; bas = [(z[0]+u*(500+18*math.sin(u*9)), z[1]-34*math.sin(u*7.2+.5)*(.35+u)+u*8) for u in [i/n for i in range(n+1)]]
    fin = [(haut[-1][0]-14, haut[-1][1]+40), (haut[-1][0]+22, haut[-1][1]+96), (haut[-1][0]-46, haut[-1][1]+140), (haut[-1][0]+4, haut[-1][1]+206), (bas[-1][0]-52, bas[-1][1]-108), (bas[-1][0]+14, bas[-1][1]-52)]
    D = Polygon(haut+fin+bas[::-1]).buffer(0); s += G_(D, NUIT)
    for u0, w_, c in ((.10, 26, J[8]), (.29, 40, J[9]), (.52, 30, J[8]), (.72, 46, J[9]), (.88, 22, J[8])):       # les plis, à peine plus clairs
        i = int(u0*n); T_ = haut[i]; Bq = bas[min(n, i+2)]; s += clip(chem(D), trait(courbe([(T_[0], T_[1]-6), (T_[0]+w_*.8, T_[1]*.66+Bq[1]*.34), (T_[0]-w_*.3, T_[1]*.3+Bq[1]*.7), (Bq[0]+w_*.4, Bq[1]+8)], 8), w_, w_*.35, c))
    s += lisere(D, 0, -4, J[1])
    # l'homme : de dos, petit, les deux mains sur la hampe
    t = 176; e = t/185; X, Y = 540, 876; _, C_ = ouvrier('casquette', random.Random(4)); H = place(fondu(unary_union([corps(feutre(), (), 2), membre([(17, 28, 6.6), (31, 40, 5.2), (38, 24, 4)]), membre([(-17, 28, 6.6), (-4, 52, 5), (34, 50, 4)])]), .6), X, Y-164*e, e); s += G_(H, NUIT)+lisere(H, 0, -2.6, J[1])
    return s+nuit(540, 600)+M.corbeaux([(170, 300, .7), (240, 250, .55), (130, 390, .5)])


# ------------------------------------------------------------ 28 · la mine se brise, son ombre est un arbre
def p28():
    """La mine se fend en deux et tombe. Sur la neige, son ombre n'est pas la sienne : c'est celle d'un grand arbre. Détruire ce monde, pour qu'il en repousse un meilleur. Pour animer : les deux moitiés basculent ; en même temps l'ombre de la mine pousse et devient un arbre."""
    M.ton('jaune'); r = random.Random(284); hz = 600; s = M.ciel(r=0, bas=hz)+M.disque(540, 330, 236)+pays2(hz+2, 28, vide=(170, 910))
    s += p(f'M-20 {hz}H1100V1400H-20Z', N[4])+clip(f'M-20 {hz}H1100V1400H-20Z', halo(540, hz+60, (980, 760, 560, 380), (teinte(N[4], J[5], .35), teinte(N[4], J[4], .55), teinte(N[3], J[3], .62), J[3]), 6, .86))
    for _ in range(170): y = hz+8+r.random()**1.3*790; x = r.uniform(-60, 1080); k = (y-hz)/500+.2; s += trait([(x, y), (x+r.uniform(40, 150)*k, y+r.uniform(-3, 3))], 5*k+1, 1, N[1] if r.random() < .5 else J[6], r.uniform(.2, .5))
    # l'ombre : un tronc qui part du pied de la mine, puis tout un feuillage qui vient jusqu'à nous
    B_, F_ = [], []
    def pousse_(x, y, a, l, w, n):
        x1, y1 = x+l*math.sin(a)*1.22, y+l*math.cos(a); c = courbe([(x, y), ((x+x1)/2+r.uniform(-.09, .09)*l, (y+y1)/2), (x1, y1)], 5)
        for i in range(len(c)-1): B_.append(os_(c[i], c[i+1], mix(w, w*.68, i/(len(c)-1)), mix(w, w*.68, (i+1)/(len(c)-1))))
        if n < 4:
            for _ in range(3): t = r.uniform(.2, 1); F_.append((mix(x, x1, t)+r.uniform(-26, 26), mix(y, y1, t)+r.uniform(-18, 18)))
        if n: [pousse_(x1, y1, a*.86+d+r.uniform(-.12, .12), l*r.uniform(.78, .98), w*.68, n-1) for d in ((-.42, .40) if n % 2 else (-.50, .04, .48))]
    pousse_(540, hz+26, 0, 132, 25, 6); B_.append(Polygon([(478, hz+18), (602, hz+18), (570, hz+90), (512, hz+90)])); U = unary_union(B_); L = []
    for x, y in F_: a = r.uniform(0, math.tau); l = r.uniform(12, 20); L.append(translate(scale(rotate(forme([(-1, 0, 1), (-.3, -.46), (.4, -.40), (1, 0, 1), (.4, .40), (-.3, .46)], 4), a, origin=(0, 0), use_radians=True), l*1.1, l, origin=(0, 0)), x, y))
    U = unary_union([U, unary_union(L)]); s += clip(f'M-20 {hz+4}H1100V1400H-20Z', G_(U.buffer(4), NUIT, .3)+G_(U, NUIT, .90))
    # la mine, cassée en deux le long d'une fente
    z = .98; m = g(f'translate({540-540*z:.1f} {hz+10-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False)); F = [(560, -40), (548, 150), (590, 236), (530, 300), (566, 372), (516, 440), (556, 516), (530, 640)]
    G, D = poly([(-40, -40)]+F+[(-40, 640)]), poly([(1120, -40)]+F+[(1120, 640)])
    s += g(f'translate(-34 14) rotate(-11 330 {hz})', clip(G, m))+g(f'translate(40 18) rotate(13 760 {hz})', clip(D, m))
    for _ in range(64): x = 540+r.gauss(0, 120); y = r.uniform(170, hz-10); q = r.uniform(4, 15); s += g(f'translate({x:.0f} {y:.0f}) rotate({r.uniform(0, 180):.0f})', p(poly([(-q, -q*.4), (q*.9, -q*.5), (q, q*.4), (-q*.7, q*.5)]), NUIT))
    for x in range(140, 960, 17): q = r.uniform(8, 25)*(1.3-abs(x-540)/560); s += S([(*w, 1) for w in galet(x, hz+6, q, q*.7, r, .25, 6)], NUIT)
    for x, y, a, b in ((250, hz-6, 96, 40), (420, hz+2, 120, 46), (660, hz+2, 126, 48), (840, hz-4, 92, 38)): s += S(galet(x, y, a, b, r, .12, 12), N[4], .38)+S(galet(x+20, y-14, a*.7, b*.7, r, .14, 11), N[3], .30)
    return s+nuit(540, 620, op=.20)


# ------------------------------------------------------------ 29 · derrière le bois, l'eau attend
def p29():
    """Même cadre que le 30, juste avant. Le puits est à gauche, un homme sur une poutre, une lanterne, une scie ; à droite, contre le bois, toute l'eau, encore calme. Pour animer : la scie va et vient, l'entaille s'allonge ; au 30, l'eau jaillit au même endroit."""
    return p30(True)


# ------------------------------------------------------------ 30 · la paroi
def sape(s, xm, yk, r):
    """Celui qui scie, dans le puits du 30 : petit, d'un seul tenant, la lanterne derrière lui."""
    s += p(poly([(xm-76, yk-7), (xm+34, yk-3), (xm+34, yk+3), (xm-76, yk+7)]), NUIT)+trait([(xm-74, yk+8), (xm+32, yk+4)], 3, 2, J[0])
    t = 262; e = t/185; X, Y = 132, yk+164*e-40*e; C = corps(feutre(), ((1, 62, 96, 25), (-1, 48, 84, 32)), 7); C = place(rotate(C, 3, origin=(0, 164)), X, Y-164*e, e)
    for x in (34, 60): s += trait([(x, -20), (x, 1420)], 6, 6, NUIT)
    s += ''.join(trait([(34, y), (60, y)], 5, 5, NUIT) for y in range(-10, 1400, 40))+p(poly([(-20, Y), (xm-78, Y-4), (xm-78, Y+30), (-20, Y+34)]), NUIT)+trait([(-20, Y+1), (xm-78, Y-3)], 5, 5, J[2])
    s += g('', halo(232, Y-46, (92, 62, 36), (J[3], J[2], J[1]), 5), .45)+lampe(232, Y-72, 1.0, False)
    m = X+62*e; s += p(poly([(m+16, yk-15), (xm-30, yk-4), (xm-30, yk+4)]+[(xm-30-i*(xm-46-m)/16, yk+4+i*.6+(4 if i % 2 else 0)) for i in range(1, 17)]), N[2])+trait([(m+16, yk-14), (xm-60, yk-6)], 3, 2, N[0])+S([(m-6, yk-16), (m+16, yk-19), (m+20, yk+13), (m-2, yk+16)], NUIT)
    s += G_(C, NUIT)+lisere(C, 3.4, -1.4, J[1])
    for _ in range(40): x = xm-84-abs(r.gauss(0, 18)); y = yk+12+r.random()*(Y-yk-16); s += el(round(x), round(y), 2.8, 2, J[0])
    x = xm+110; s += S([(x, yk-160, 1), (x+16, yk-60), (x+20, yk+4), (x+15, yk+70), (x, yk+160, 1)], N[0], .5)     # l'eau, déjà collée à l'endroit de l'entaille
    return s+nuit(440, 700, op=.20)
def p30(avant=False):
    """La même paroi, vue par la tranche. D'un côté le puits, de l'autre toute l'eau. L'entaille est là, et l'eau pousse. Pour animer : les pièces de bois glissent un peu vers la gauche, l'eau gicle, l'ombre du fond avance."""
    r = random.Random(301); xm = 372; s = fond('#101b21')
    for i, (d, c) in enumerate(((0, '#50666f'), (120, '#425863'), (250, '#354a55'), (390, '#293c46'), (540, '#1e2e37'))):              # l'eau : de grandes nappes qui viennent s'écraser contre le bois
        s += p(poly(lissage([(xm+80+d*.9, -40, 1), (xm+150+d+40*math.sin(i), 160), (xm+90+d+20*math.cos(i*2), 420), (xm+60+d*.72, 690), (xm+110+d+30*math.sin(i*3), 960), (xm+80+d, 1200), (xm+140+d, 1420, 1), (1120, 1420, 1), (1120, -40, 1)], 8)), c)
    s = fond('#50666f')+s[len(fond('#101b21')):]
    for i in range(0 if avant else 20):                                      # des filets qui convergent tous vers l'entaille
        a = -1.0+2.0*(i+r.uniform(.1, .9))/20; D_ = r.uniform(520, 1000); d0 = r.uniform(40, 330); b = r.uniform(-.30, .30); x0, y0 = xm+118, 698; A = [(x0+d*math.cos(a+b*(d/D_)), y0+d*math.sin(a+b*(d/D_))) for d in [d0+(D_-d0)*u/26 for u in range(27)]]; m = [(4+9*r.random())*math.sin(math.pi*u/26)**.8+.6 for u in range(27)]; c = N[1] if i % 3 else '#0f1a20'; s += p(poly([(x, y-w/2) for (x, y), w in zip(A, m)]+[(x, y+w/2) for (x, y), w in list(zip(A, m))[::-1]]), c, op=.11 if i % 3 else .20)
    for _ in range(24 if avant else 80): x, y, q = r.uniform(xm+130, 1080), r.uniform(0, 1360), r.uniform(3, 11); s += el(round(x), round(y), round(q, 1), round(q, 1), 'none', N[1], 2.2, .5)
    s += p(f'M-20 -20H{xm-60}V1420H-20Z', '#080c0e')+clip(f'M-20 -20H{xm-40}V1420H-20Z', halo(150, 690, (420, 310, 210, 120), (J[9], J[8], J[7], J[6]) if not avant else (J[7], J[6], J[5], J[4]), 4, 1.1))
    # les pièces de bois, vues en bout
    h = 196; y = -90; j = 0
    while y < 1400:
        f = 0 if avant else -46*math.exp(-((y+h/2-700)/190)**2); P_ = lissage([(xm-68+f, y+8), (xm+f, y+4), (xm+96+f, y+8), (xm+101+f, y+h/2), (xm+97+f, y+h-6), (xm+f, y+h-3), (xm-66+f, y+h-7), (xm-71+f, y+h/2)], 5); t = 3.0+abs(y+h/2-700)/170; s += p(poly([(xm-76+f, y), (xm+108+f, y), (xm+108+f, y+h), (xm-76+f, y+h)]), NUIT)+p(poly(P_), lum(t+1)); C = clip(poly(P_), ''.join(S(galet(xm+14+f+r.uniform(-12, 12), y+h/2, a, a*1.05, r, .05, 12), lum(t+(1.1 if i % 2 else -.1))) for i, a in enumerate((104, 86, 69, 53, 38, 24, 11)))+trait(courbe([(xm+14+f, y+h/2), (xm-20+f, y+h/2+30), (xm-60+f, y+h/2+38)], 5), 5, 9, NUIT)); s += C+trait([(xm-66+f, y+14), (xm-68+f, y+h-14)], 6, 6, lum(max(0, t-2.2))); y += h; j += 1
    # l'entaille : entre deux pièces, presque de part en part
    yk = -90+196*4; f = -40
    if avant: return sape(s, xm, yk, r)
    s += p(poly([(xm-90+f, yk-15), (xm+74+f, yk-8), (xm+118+f, yk-1), (xm+74+f, yk+8), (xm-90+f, yk+16)]), NUIT)+p(poly([(xm+130+f, yk-4), (xm-80+f, yk-9), (xm-80+f, yk+9), (xm+130+f, yk+4)]), N[1])
    for a, w_, op in ((0, 20, .95), (26, 10, .8), (-26, 10, .8), (52, 7, .6), (-46, 6, .6)): A = [(xm-76+f-u*330, yk+a*u+u*u*(520+a*3)) for u in [i/18 for i in range(19)]]; s += trait(A, w_*.7, w_*2.4, N[1] if a else N[0], op)
    for _ in range(90): u = r.random(); x = xm-80+f-u*330+r.uniform(-20, 20); y = yk+u*u*520+r.uniform(-60, 90)*u; q = r.uniform(2.4, 8); s += S(galet(x, y, q, q*1.2, r, .2, 7), N[0], .9, n=3) if x < xm-90+f else ''
    return s+nuit(500, 700, op=.22)


# ------------------------------------------------------------ 31 · le même puits, et cette fois il descend
def p31():
    """Le cadre du 22, quand il jurait de ne plus redescendre. Cette fois, une cage éclairée s'enfonce dans le puits ; au-dessus d'elle, l'eau perce déjà. Pour animer : la petite lumière descend tout le puits, le filet d'eau la suit."""
    return p22(True)


# ------------------------------------------------------------ 40 · le même champ, plus tard
def p40():
    """Le cadre du 39. Ils sont tous sortis : debout, jusqu'à l'horizon. Pour animer : ceux du 39 finissent de monter, les suivants arrivent du fond."""
    vert(); r = random.Random(390); hz = 560; vy = hz-26; s = M.ciel(r=0, bas=hz)+M.disque(540, hz-150, 200)+pays2(hz+2, 39, vide=(300, 780)).replace(J[4], V[2])+p(f'M-20 {hz}H1100V1400H-20Z', TERRE[1]); q = lambda u, y: 540+u*(y-vy)
    Y = [hz+i*i*.53 for i in range(41)]
    for i in range(48): a = -9.6+i*.40; s += p(poly([(q(a, y), y) for y in Y]+[(q(a+.17, y), y) for y in Y[::-1]]), TERRE[2])+p(poly([(q(a+.15, y), y) for y in Y]+[(q(a+.26, y), y) for y in Y[::-1]]), V[3])
    y = hz+7; L = []
    while y < 1660:
        k = (y-vy)/860; w = 118*k+3; x = -40-r.random()*w
        while x < 1130: L.append((y+r.uniform(-20, 20)*k, x, k*r.uniform(.90, 1.12))); x += w*r.uniform(.72, 1.5)
        y += 7+104*k
    for y, x, k in sorted(L):
        e = 330*k/190; T_, C_ = ouvrier(r.choice(GENRES[:10]), r); C_, T_ = place(C_, x, y-164*e, e), place(T_, x, y-164*e, e); dx = max(-1, min(1, (540-x)/200))*(1+2.4*k); s += G_(C_, NUIT)+lisere(C_, dx, -1-1.6*k, lum(3.4+k*2.6+abs(x-540)/420) if 0 else V[min(5, int(1.6+k*2.2+abs(x-540)/330))])+G_(T_, NUIT)+lisere(T_, dx, -1-1.8*k, V[min(4, int(.6+k*1.6+abs(x-540)/330))])
    return s+nuit(540, 640)


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (21, 26, 27, 28, 29, 30, 31, 40)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
