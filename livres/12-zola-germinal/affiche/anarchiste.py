"""Germinal en jaune, plans 21 et 26 à 34 : le mur, le pont, l'anarchiste, le puits scié, l'eau, le noir. python3 livres/12-zola-germinal/affiche/anarchiste.py [numéros] → out/germinal-jaune"""
from retour import *


# ------------------------------------------------------------ 21 · le même mur qu'au 11
def p21():
    """Le mur du plan 11, où son ombre était géante. Maintenant les ombres géantes sont celles de la foule, des pierres dans les mains, et lui n'a plus que sa taille. Pour animer : les bras se lèvent, les pierres partent, les ombres grandissent sur le mur."""
    r = random.Random(211); s = fond(NUIT)+briques(-20, -10, 1100, 900, lambda x, y: 2.5+math.hypot(x-540, (y-830)*.80)/118, 31, h=34, l=82)
    def brandi(x, y, k, sg, a1, a2, q, plein=True):                           # quelqu'un de dos, un bras levé, une pierre au bout
        g_ = r.choice(GENRES[:7]); T_, C_ = de_dos_(g_, r); A = bras_((sg*17, 26), sg*a1, sg*a2, 30, 29, (6.6, 5.6, 4.6)); h = (sg*17+30*math.sin(math.radians(sg*a1))+32*math.sin(math.radians(sg*a2)), 26+30*math.cos(math.radians(a1))+32*math.cos(math.radians(a2))); P_ = Polygon(lissage(galet(h[0], h[1]-4, q, q*.8, r, .2, 8), 4)); return place(unary_union([C_, T_, A]), x, y, k), place(P_, x, y, k)
    O = []
    for x, y, k, sg, a1, a2, q in ((110, 640, 5.2, 1, 146, 170, 11), (330, 720, 4.4, -1, 152, 184, 10), (770, 700, 4.7, 1, 150, 188, 10), (985, 630, 5.4, -1, 144, 168, 11)): O += brandi(x, y, k, sg, a1, a2, q)
    U = unary_union(O); s += clip('M-20 -20H1100V884H-20Z', G_(U.buffer(12), NUIT, .30)+G_(U, NUIT, .80))
    s += p('M-20 884H1100V1400H-20Z', J[9])+trait([(-20, 884), (1100, 884)], 5, 5, J[4])
    s += S(galet(540, 903, 210, 26, r, .06, 14), J[6])+S(galet(540, 900, 120, 15, r, .06, 14), J[4])
    F = place(orateur((14, 8), (-14, -8)), 540, 893, 1.06); s += G_(translate(F, 20, -8), NUIT, .45)+el(540, 894, 28, 4, NUIT, op=.6)+G_(F, NUIT)
    for x, y, q in ((452, 896, 9), (604, 902, 12), (650, 892, 7), (410, 908, 13), (502, 912, 8), (708, 906, 11)): s += S(galet(x, y, q, q*.72, r, .2, 8), NUIT)+trait([(x-q*.6, y-q*.5), (x+q*.5, y-q*.55)], 2.4, 1.4, J[3])
    for x, y, q, u, v in ((420, 700, 15, -40, 60), (646, 672, 17, 44, 66), (356, 560, 19, -46, 74), (560, 610, 14, 8, 80), (724, 540, 20, 50, 80), (480, 790, 12, -24, 46), (612, 780, 11, 26, 44)): s += p(poly([(x-q*.7, y), (x+u*1.5, y+v*1.6), (x+q*.7, y)]), NUIT, op=.20)+S(galet(x, y, q, q*.8, r, .2, 8), NUIT)+trait([(x-q*.5, y-q*.62), (x+q*.5, y-q*.60)], 3, 2, J[1])
    for i in range(13):
        k = .58+i*.085; y = 1000+i*21+i*i*1.3; n = round(20-i*.95)
        for j in range(n):
            x = 540+(j-(n-1)/2)*1220/n+r.uniform(-14, 14)
            if r.random() < (.40 if i < 7 else .16): C_, P_ = brandi(x, y, k, r.choice((-1, 1)), r.uniform(138, 160), r.uniform(164, 192), r.uniform(8, 11)); s += G_(P_, NUIT)+lisere(P_, 0, -2.4, J[2]); H = C_
            else: T_, C_ = de_dos_(r.choice(GENRES[:10]), r); H = place(unary_union([C_, T_]), x, y, k)
            s += G_(H, NUIT)+lisere(H, max(-2.4, min(2.4, (540-x)/110)), -2.2, lum(2.2+i*.45+abs(x-540)/260))
    return s+nuit(540, 740)+poussiere(30, 200, 200, 880, 860, 5)


# ------------------------------------------------------------ 26 · le pont
def feutre(): return unary_union([tete_('nu'), forme([(-19, -6), (-10, -9.6), (-9.6, -20), (-3, -23), (4, -21.4), (9.6, -19), (10, -9.6), (19, -7), (12, -3.6), (-12, -3.4)])])
def debout(tete, r, bras=None):
    """Un corps d'ouvrier avec la coiffe voulue ; bras = (côté, angle épaule, angle coude) remplace un bras. Pieds à +164."""
    _, C_ = ouvrier('casquette', r); L = [C_, tete]
    if bras: sg, a, b = bras; L.append(bras_((sg*16, 28), sg*a, sg*b, 27, 27, (6.2, 5.4, 4.4)))
    return unary_union(L)
def p26():
    """Un pont sur le canal, à l'aube. Deux lampes arrivent d'un côté ; au milieu, un homme leur barre la route. Tout se répète dans l'eau noire. Pour animer : il tend le bras, les lampes s'arrêtent, l'eau tremble."""
    M.ton('jaune'); r = random.Random(260); W = 900; s = M.ciel(r=0, bas=W-60)+halo(700, 640, (470, 350, 240, 140), ('#28353a', '#3e4634', '#6d6e33', '#a8a33b'), 5, .85)+pays2(W-46, 26, vide=(560, 1000)); z = .34; s += g(f'translate({820-540*z:.1f} {W-42-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False))+p(f'M-20 {W-48}H1100V{W}H-20Z', NUIT)
    tab = lambda x: 706-58*math.exp(-((x-560)/330)**2)                       # le dos du pont
    X = list(range(-20, 1111, 12)); arche = Polygon([(560+250*math.cos(a), W+6-190*math.sin(a)) for a in [math.pi*i/40 for i in range(41)]]); B = Polygon([(x, tab(x)) for x in X]+[(1110, W+4), (-20, W+4)]).difference(arche); o = G_(B, NUIT)
    for _ in range(330):
        x, y = r.uniform(0, 1080), r.uniform(720, W-6)
        if B.contains(Point(x, y).buffer(14)): o += S(galet(x, y, r.uniform(12, 24), r.uniform(6, 10), r, .14, 8), teinte(NUIT, J[7] if r.random() < .6 else N[5], r.uniform(.2, .7)), n=4)
    for i in range(25): a = math.pi*(i+.5)/25; o += trait([(560+254*math.cos(a), W+4-194*math.sin(a)), (560+282*math.cos(a), W+4-222*math.sin(a))], 25, 28, teinte(NUIT, J[7], .35+.3*(i % 2)))
    o += trait([(x, tab(x)-1) for x in X], 9, 9, N[2])+trait([(560+252*math.cos(math.pi*i/40), W+4-192*math.sin(math.pi*i/40)) for i in range(4, 37)], 3, 3, J[4])
    t = 150; e = t/190; H = lambda P, x, sens=1: place(P, x, tab(x)-164*e, e, sens)
    for x, T_, sg in ((250, 'casquette', 1), (340, 'bonnet', 1)):
        P_ = H(debout(tete_(T_), r), x); lx, ly = x+34*e, tab(x)-86*e; o += g('', halo(lx, ly+20, (92, 62, 36), (J[5], J[4], J[3]), x), .5)+G_(P_, NUIT)+lisere(P_, 2.2, -1, J[2])+(G_(H(tete_('bonnet'), x), J[2])+lisere(H(tete_('bonnet'), x), 2, -2, J[0]) if T_ == 'bonnet' else '')+lampe(lx, ly, .62*e, False)
    P_ = H(debout(feutre(), r, (-1, 92, 96)), 566); o += G_(P_, NUIT)+lisere(P_, 2.4, -1.4, J[1])+el(round(566-11*e), round(tab(566)-160*e), 3.4, 3, J[0])
    s += o
    # l'eau
    s += p(f'M-20 {W}H1100V1400H-20Z', '#10181c')+clip(f'M-20 {W}H1100V1400H-20Z', halo(700, W+150, (420, 290, 170), ('#1f2a2b', '#363c2f', '#5b5d31'), 9, .9)+g(f'matrix(1 0 0 -.92 0 {W*1.92:.0f})', o, .72))
    for _ in range(210): y = W+6+r.random()**1.2*480; k = (y-W)/300+.2; x = r.uniform(-60, 1080); l = r.uniform(30, 150)*k; s += S([(x, y, 1), (x+l*.4, y-2.6*k), (x+l, y, 1), (x+l*.5, y+2.8*k)], (J[5] if abs(x+l/2-700) < 240 and r.random() < .6 else N[5]) if r.random() < .55 else '#0b1114', r.uniform(.4, .8), n=3)
    return s+trait([(-20, W), (1100, W)], 4, 4, N[4])+nuit(520, 720)+M.flocons(80, 26, c=N[2])


# ------------------------------------------------------------ 27 · il regarde le monde
def p27():
    """Derrière lui, sur la hauteur. Tout le pays est à ses pieds, minuscule. Pour animer : la fumée de sa cigarette monte et finit par recouvrir le pays."""
    M.ton('jaune'); r = random.Random(270); H0 = 640; s = M.ciel(r=0, bas=H0)+halo(650, H0+10, (520, 390, 270, 160), ('#27343a', '#3b4334', '#67682f', '#a19d3a'), 4, .70)+pays2(H0+3, 27)
    for i, (y, c) in enumerate(((H0, N[5]), (H0+70, '#223038'), (H0+160, '#1c282f'), (H0+280, '#151f25'))):
        s += S([(-20, y+6, 1)]+[(x, y+(5+i*7)*math.sin(x/(120+30*i)+i*2)) for x in range(80, 1080, 100)]+[(1100, y, 1), (1100, 1400, 1), (-20, 1400, 1)], c)
        x = r.uniform(-30, 20); k = .42+i*.24
        while x < 1090 and i < 3:                                              # des corons, des rues, des fenêtres
            if r.random() < .62: s += M.maison(x, y+46+i*22+r.uniform(-10, 10)+8*math.sin(x/90), 40*k, 26*k, NUIT, True, True, r)
            x += r.uniform(30, 62)*k
    for x, y, z in ((742, H0+46, .30), (300, H0+30, .18), (935, H0+22, .16)): s += g(f'translate({x-540*z:.1f} {y-760*z:.1f}) scale({z})', M.mine(ouverte=True, fumee=False))
    # la hauteur, l'homme
    s += S([(-20, 1120, 1), (200, 1096), (420, 1130), (700, 1200), (1100, 1236, 1), (1100, 1400, 1), (-20, 1400, 1)], NUIT)+trait(courbe([(-20, 1120), (200, 1096), (420, 1130), (700, 1200), (1100, 1236)], 9), 6, 4, N[3])
    for _ in range(46): x = r.uniform(0, 1080); y = 1112+max(0, x-300)*.15+r.uniform(0, 12); s += trait(courbe([(x, y+10), (x+r.uniform(-6, 6), y-14), (x+r.uniform(-16, 16), y-r.uniform(26, 54))], 3), 3.4, 1, NUIT)
    k = 6.0; x, y = 330, 880; T_ = feutre(); _, C_ = de_dos_('nu', random.Random(3)); C_ = place(unary_union([C_, forme([(-17, 17), (-9, 3), (0, 6), (9, 3), (17, 17), (0, 24)])]), 0, 0, 1); C_ = translate(scale(C_, k*1.32, k, origin=(0, 14)), x, y+14*(k-1)); T_ = place(rotate(T_, 3, origin=(0, 5)), x, y, k)
    s += G_(C_, NUIT)+lisere(C_, 6, -4, J[3])+G_(T_, NUIT)+lisere(T_, 6, -5, J[1])
    # la cigarette, la fumée
    cx, cy = x+15*k, y+3*k; s += trait([(x+8*k, y+2.4*k), (cx, cy)], 9, 8, N[1])+el(cx+4, cy, 8, 7, J[0])+el(cx+4, cy, 15, 14, J[2], op=.4)
    for i, (d, w, c, op) in enumerate(((0, 150, N[4], .34), (26, 96, N[3], .42), (-16, 54, N[2], .46), (8, 22, N[1], .5))): A = courbe([(cx+6, cy-12), (cx+34+d*.3, 760), (cx-10+d*.6, 640), (cx+70+d, 500), (cx+20+d, 350), (cx+190+d*2, 210), (cx+150+d*2, 60), (cx+420+d*2, -60)], 10); s += trait(A, 5, w, c, op)
    return s+nuit(560, 680, op=.18)


# ------------------------------------------------------------ 28 · le vieux monde s'écroule
def facade(w, h, r, style):
    """Une façade riche, posée en (0, 0), qui monte."""
    o = p(poly([(-w/2, 0), (-w/2, -h), (w/2, -h), (w/2, 0)]), NUIT)
    if style == 0: o += S([(-w/2-6, -h, 1), (-w/2+8, -h-w*.36), (w/2-8, -h-w*.36), (w/2+6, -h, 1)], J[10])+p(poly([(-w*.3, -h-w*.3), (-w*.3, -h-w*.56), (-w*.18, -h-w*.56), (-w*.18, -h-w*.3)]), NUIT)
    if style == 1: o += p(poly([(-w/2-8, -h), (0, -h-w*.34), (w/2+8, -h)]), NUIT)+trait([(-w/2-6, -h), (0, -h-w*.34)], 4, 3, J[4])
    if style == 2: o += S([(-w*.42, -h, 1), (-w*.40, -h-w*.30), (0, -h-w*.62), (w*.40, -h-w*.30), (w*.42, -h, 1)], NUIT)+trait([(0, -h-w*.6), (0, -h-w*.86)], 6, 2, NUIT)
    o += trait([(-w/2-5, -h), (w/2+5, -h)], 8, 8, J[9])+trait([(-w/2-5, -h-3), (w/2+5, -h-3)], 2.4, 2.4, J[5]); n = max(2, int(w/34))
    for y in range(26, int(h)-26, 50):
        o += trait([(-w/2, -y+8), (w/2, -y+8)], 2, 2, J[8])
        for i in range(n): x = -w/2+(i+.5)*w/n; o += S([(x-7, -y, 1), (x-7, -y-22), (x, -y-29), (x+7, -y-22), (x+7, -y, 1)], J[3] if r.random() < .3 else J[8], n=3)
    A = [(r.uniform(-.2, .2)*w, -h)]
    while A[-1][1] < -h*.18: A.append((A[-1][0]+r.uniform(-.17, .17)*w, A[-1][1]+r.uniform(.07, .14)*h))
    return o+trait(A, 9, 1.5, J[3])
def p28():
    """La ville des riches s'effondre dans une faille. Au milieu, un jeune arbre pousse. Pour animer : les façades basculent et s'enfoncent, l'arbre monte à leur place."""
    r = random.Random(280); s = fond('#11181c')+halo(540, 640, (720, 590, 470, 360, 262, 176), (J[9], J[8], J[7], J[6], J[5], J[4]), 4)+halo(540, 640, (120,), (J[3],), 9)
    for x, h, w in ((40, 250, 90), (130, 340, 80), (225, 220, 96), (310, 290, 70), (770, 280, 74), (850, 230, 90), (940, 350, 84), (1040, 260, 90)): s += g(f'translate({x} 930) rotate({(540-x)*.020:.1f})', p(poly([(-w/2, 0), (-w/2, -h), (0, -h-r.uniform(10, 50)), (w/2, -h), (w/2, 0)]), J[8]))
    s += trait([(212, 930), (246, 520)], 44, 26, J[8])+trait([(868, 930), (846, 470)], 42, 26, J[8])
    for x, y, w, h, a, st in ((-10, 1010, 190, 520, 5, 0), (172, 1016, 170, 430, 13, 2), (300, 1050, 140, 330, 17, 1), (1090, 1010, 190, 540, -4, 0), (905, 1014, 176, 450, -12, 1), (786, 1054, 140, 320, -19, 2)): s += g(f'translate({x} {y}) rotate({a})', facade(w, h, r, st))
    # la faille
    s += S([(-20, 970, 1), (150, 986), (300, 1006), (404, 1040, 1), (440, 1110), (430, 1200, 1), (478, 1290), (470, 1420, 1), (-20, 1420, 1)], '#0a0e10')+S([(1100, 966, 1), (930, 984), (780, 1004), (682, 1044, 1), (640, 1120), (656, 1210, 1), (606, 1300), (612, 1420, 1), (1100, 1420, 1)], '#0a0e10')
    for P_ in ([(-20, 970), (150, 986), (300, 1006), (404, 1040)], [(1100, 966), (930, 984), (780, 1004), (682, 1044)]): s += trait(courbe(P_, 8), 4, 7, J[4])
    s += trait(courbe([(404, 1040), (440, 1110), (430, 1200), (478, 1290), (470, 1420)], 8), 7, 3, J[4])+trait(courbe([(682, 1044), (640, 1120), (656, 1210), (606, 1300), (612, 1420)], 8), 7, 3, J[4])
    for _ in range(70):                                                      # des gravats
        x = r.uniform(120, 960); y = 990+34*math.exp(-((x-540)/190)**2)+r.uniform(-16, 26); q = r.uniform(5, 22)
        if abs(x-540) > 130: s += S([(*z, 1) for z in galet(x, y, q, q*.7, r, .25, 5)], NUIT)+trait([(x-q*.5, y-q*.5), (x+q*.5, y-q*.5)], 2.4, 1, J[5])
    for _ in range(40): a = r.uniform(0, math.tau); d = r.uniform(150, 430); x, y = 540+d*math.cos(a), 660+d*.9*math.sin(a); q = r.uniform(5, 19); s += g(f'translate({x:.0f} {y:.0f}) rotate({r.uniform(0, 180):.0f})', p(poly([(-q, -q*.45), (q, -q*.5), (q*.9, q*.45), (-q*.8, q*.5)]), NUIT)+trait([(-q, -q*.45), (q, -q*.5)], 2.6, 2, J[2]))
    # l'arbre
    T_ = courbe([(542, 1420), (536, 1240), (548, 1060), (538, 900), (542, 760)], 10); s += trait(T_, 40, 12, NUIT)+trait([(x-8, y) for x, y in T_[:-4]], 5, 2, J[3])
    for y, sg, L in ((1010, -1, 120), (960, 1, 132), (900, -1, 118), (850, 1, 112), (806, -1, 88), (780, 1, 80), (764, -1, 44), (762, 1, 40)):
        q = courbe([(541, y), (541+sg*L*.4, y-L*.36), (541+sg*L*.8, y-L*.86)], 6); s += trait(q, 11, 3, NUIT)
        for j in range(3, 13, 1):
            a, b = q[min(j, len(q)-1)]; u = -sg if j % 2 else sg; l = r.uniform(17, 27); F = [(a, b, 1), (a+u*l*.4, b-l*.62), (a+u*l*1.1, b-l*.8, 1), (a+u*l*.8, b-l*.12)]; s += S(F, J[1] if r.random() < .35 else J[2] if r.random() < .5 else NUIT, n=4)
    return s+nuit(540, 700)+poussiere(60, 160, 300, 920, 1000, 28)


# ------------------------------------------------------------ 29 · il scie
def p29():
    """Un mur de planches, au fond du vide, haut comme une cathédrale. Un homme tout petit, une allumette. Pour animer : la scie va et vient, l'allumette tremble, des gouttes perlent le long du trait."""
    r = random.Random(290); lx, ly = 470, 806; s = fond(NUIT); niv = lambda x, y: 1.3+math.hypot((x-lx)*1.02, (y-ly)*.86)/62+abs(x-540)/330; x = -30
    while x < 1100:
        w = (66-abs(x-540)*.055)*r.uniform(.84, 1.12); y = -20-r.uniform(0, 90)
        while y < 1390:
            h = r.uniform(150, 260); n = 5
            for i in range(n):
                a, b = y+h*i/n, y+h*(i+1)/n; s += p(poly([(x+2, a+(3 if i == 0 else -1)), (x+w-2, a+(3 if i == 0 else -1)), (x+w-2, b), (x+2, b)]), lum(niv(x+w/2, (a+b)/2)+r.uniform(-.25, .25)+((x*7) % 3-1)*.25))
            t = niv(x+w/2, y+h/2)
            if t < 9: s += trait([(x+4, y+5), (x+4, y+h-3)], 2.6, 2.6, lum(t-1))+''.join(trait(courbe([(u := x+r.uniform(8, w-8), v := y+r.uniform(8, h*.5)), (u+r.uniform(-4, 4), v+h*.2), (u+r.uniform(-3, 3), v+h*.42)], 3), 2.6, 1, lum(t+1.4)) for _ in range(3))
            y += h
        x += w
    for y in (70, 330, 590, 1010, 1270):                                      # les cercles de fer
        A = [(x, y+20*math.sin(math.pi*(x+20)/1120)) for x in range(-20, 1111, 14)]; s += trait(A, 30, 30, NUIT)+''.join(trait([(x, q-11), (x+15, q-11)], 3.4, 3.4, lum(niv(x, q)-.6)) for x, q in A if niv(x, q) < 10)+''.join(el(x, round(q), 5, 5, lum(niv(x, q)+.6)) for x, q in A[3::7])
    s += g('', halo(lx, ly, (170, 112, 62), (J[3], J[2], J[1]), 4), .22)
    # le trait de scie : il traverse trois planches ; l'eau y perle
    s += trait([(500, 760), (770, 752)], 9, 8, NUIT)+trait([(504, 767), (766, 759)], 2.6, 2, J[1])
    for x in range(520, 770, 17): h = r.uniform(20, 190); s += trait([(x, 762), (x+r.uniform(-2, 2), 762+h)], 3.6, 1.6, N[1], .75)+el(x, round(764+h), 3.6, 5.4, N[0])
    # la poutre, l'homme à cheval dessus
    s += trait([(-20, 936), (1100, 924)], 50, 46, NUIT)+trait([(150, 911), (860, 903)], 5, 4, J[2])+trait([(150, 911), (300, 910)], 5, 5, J[4])
    k = 1.0; X, Y = 430, 822; C = unary_union([forme([(-7, -72), (-19, -66), (-24, -50), (-20, -20), (-24, 18), (-14, 28), (16, 28), (24, 18), (20, -20), (24, -50), (18, -66), (7, -72)]), membre([(0, -66, 8), (0, -76, 7)]), place(feutre(), 1, -84, 1.0), membre([(-14, 20, 11), (-34, 34, 9), (-38, 78, 7)]), membre([(14, 20, 11), (36, 32, 9), (40, 78, 7)]), forme([(-46, 74), (-48, 90, 1), (-28, 90, 1), (-31, 74)]), forme([(33, 74), (31, 90, 1), (52, 90, 1), (48, 74)]), membre([(19, -56, 7.4), (46, -52, 6.2), (72, -62, 5)]), membre([(-18, -56, 7.4), (-30, -30, 6.2), (4, -20, 5)])]); C = place(fondu(C, 1), X, Y, k)
    s += p(poly([(498, 748), (636, 742), (640, 757), (500, 772)]), N[2])+p(poly([(500+i*9, 771-i*1.0) if i % 2 == 0 else (500+i*9, 765-i*1.0) for i in range(16)]+[(636, 750), (500, 760)]), N[2])+trait([(500, 750), (636, 744)], 3.4, 3, N[0])+S([(480, 744), (506, 740), (508, 778), (482, 780)], NUIT)
    s += G_(C, NUIT)+lisere(C, 3.4, -1.6, J[1])
    s += trait([(436, 800), (lx, ly-8)], 4, 3, J[4])+S([(lx-2, ly-4), (lx-9, ly-20), (lx+1, ly-44, 1), (lx+10, ly-20), (lx+4, ly-4)], J[0])
    for x in (884, 906): s += trait([(x, -20), (x+3, 1400)], 7, 7, NUIT)
    return s+nuit(500, 780, op=.30)


# ------------------------------------------------------------ 30, 31 · la mince paroi
def noye(cage=False):
    """La coupe du 22, de plus près : le puits n'était qu'un tube de bois au milieu d'une mer souterraine."""
    M.ton('jaune'); r = random.Random(300); s = fond('#1a262d'); px, pw = 540, 118
    C = ['#3d525c', '#354953', '#2d404a', '#263740', '#1f2e36', '#19262d', '#131e24', '#0e171c']
    for i, c in enumerate(C): y = 150+i*142; s += p(poly([(x, y+(16+i)*math.sin(x/(92+i*9)+i*1.9)+7*math.sin(x/37+i)) for x in range(-20, 1111, 10)]+[(1110, 1420), (-20, 1420)]), c)
    for _ in range(230):                                                     # les courants : longs, presque plats
        x, y = r.uniform(-160, 1060), r.uniform(190, 1390); l = r.uniform(90, 330); i = min(7, int((y-150)/142)); h = r.uniform(4, 9); f = r.uniform(0, 6); s += trait([(x+l*j/20, y+h*math.sin(j*.32+f)) for j in range(21)], r.uniform(2, 6), 1, teinte(C[i], N[1] if r.random() < .6 else NUIT, r.uniform(.08, .26)))
    for _ in range(60): x, y, q = r.uniform(0, 1080), r.uniform(240, 1380), r.uniform(2, 7); s += el(round(x), round(y), round(q, 1), round(q, 1), 'none', N[2], 1.6, .5)
    s += p(poly([(-20, -20), (1110, -20)]+[(x, 128+12*math.sin(x/71)+7*math.sin(x/29)) for x in range(1110, -21, -10)]), '#0c1215')+trait([(x, 128+12*math.sin(x/71)+7*math.sin(x/29)) for x in range(-20, 1111, 10)], 5, 5, N[4])
    for _ in range(80): x, y = r.uniform(-20, 1080), r.uniform(0, 108); s += S(galet(x, y, r.uniform(12, 34), r.uniform(6, 13), r, .2, 7), teinte('#0c1215', J[6], r.uniform(.1, .4)), n=4)
    # le puits
    s += p(f'M{px-pw} -20H{px+pw}V1420H{px-pw}Z', '#070b0d'); cy = 742
    y0 = 560 if cage else cy-40; s += clip(f'M{px-pw} -20H{px+pw}V1420H{px-pw}Z', halo(px+(0 if cage else 104), y0+70, (300, 214, 136) if cage else (170, 112, 60), (J[8], J[7], J[6]), 4, 1.3))
    for x in (px-46, px+46): s += trait([(x, -20), (x, 1420)], 6, 6, J[8])
    for sg in (-1, 1):
        for y in range(-20, 1400, 38): t = 4.2+abs(y-y0-60)/170; s += p(poly([(px+sg*pw, y+2), (px+sg*(pw+19), y+2), (px+sg*(pw+19), y+36), (px+sg*pw, y+36)]), lum(t+r.uniform(-.4, .4)))
        for y in range(40, 1400, 190): s += p(poly([(px+sg*(pw-10), y), (px+sg*(pw+28), y), (px+sg*(pw+28), y+17), (px+sg*(pw-10), y+17)]), NUIT)+trait([(px+sg*(pw-8), y+3), (px+sg*(pw+24), y+3)], 3, 3, J[5])
    # la plaie : les planches sciées font ventre, l'eau perce
    s += p(poly([(px+pw-3, cy-86), (px+pw+22, cy-84), (px+pw+8, cy-8), (px+pw-26, cy-3)]), J[3])+p(poly([(px+pw-26, cy+6), (px+pw+8, cy+4), (px+pw+22, cy+80), (px+pw-3, cy+82)]), J[4])+trait([(px+pw-30, cy+1), (px+pw+24, cy)], 7, 5, NUIT)
    for a, w, op in ((0, 9, .95), (14, 6, .8), (-12, 5, .8), (26, 4, .6)): A = [(px+pw-24-u*(150+a), cy+a*.5+u**2.4*(760+a*8)) for u in [i/20 for i in range(21)] if px+pw-24-u*(150+a) > px-pw+4]; s += trait(A, w, w*2.0, N[1], op)
    for _ in range(50): u = r.random(); x = px+pw-30-u*170; y = cy+u**2.4*760+r.uniform(-30, 60); q = r.uniform(1.6, 5); s += el(round(x), round(y), round(q, 1), round(q*1.3, 1), N[0], op=.85) if x > px-pw+6 else ''
    if cage:
        x0, x1, yb = px-92, px+72, 716; s += trait([(px-8, -20), (px-8, 540)], 7, 7, NUIT)+trait([(px-11, -20), (px-11, 540)], 2, 2, J[4])+trait([(px-8, 530), (x0+4, 576)], 5, 5, NUIT)+trait([(px-8, 530), (x1-4, 576)], 5, 5, NUIT)+p(poly([(x0-4, 570), (x1+4, 570), (x1+4, 584), (x0-4, 584)]), NUIT)+p(poly([(x0, 584), (x1, 584), (x1, yb), (x0, yb)]), J[4], op=.55)
        for i, (g_, u) in enumerate((('casquette', 20), ('bonnet', 58), ('casquette', 100), ('cuir', 142))):
            e = 112/185; T_, C_ = ouvrier(g_, r); X = x0+u; C_, T_ = place(C_, X, yb-164*e, e), place(T_, X, yb-164*e, e); s += G_(C_, NUIT)+lisere(C_, 1.4, -1, J[2])+G_(T_, J[2] if g_ == 'bonnet' else NUIT)+lisere(T_, 1.2, -1.4, J[0] if g_ == 'bonnet' else J[2])
        s += p(poly([(x0-5, yb), (x1+5, yb), (x1+5, yb+15), (x0-5, yb+15)]), NUIT)+trait([(x0-5, yb+2), (x1+5, yb+2)], 3, 3, J[3])+''.join(trait([(x, 580), (x, yb)], 5, 5, NUIT) for x in (x0, x1))+trait([(x0, 654), (x1, 654)], 3.4, 3.4, NUIT)+lampe(px-8, 586, .42, False)
    return s+nuit(540, 700)
def p30():
    """La coupe : une mer de chaque côté, une mince paroi de bois. Pour animer : les planches sciées gonflent, le jet perce."""
    return noye()
def p31():
    """Même cadre. La cage descend devant la plaie, quatre personnes dedans. Pour animer : la cage glisse vers le bas ; rien d'autre ne bouge que l'eau."""
    return noye(True)


# ------------------------------------------------------------ 32 · l'eau
def p32():
    """La galerie du 6, même cadre. L'eau arrive du fond et vient sur nous. Pour animer : la vague grossit, les lampes du plafond s'éteignent l'une après l'autre."""
    r = random.Random(320); s = fond(NUIT); D = [1.12, .92, .75, .61, .495, .40, .32, .255, .205]; s += p('M150 100H930V900H150Z', J[6])+halo(FX, FY+30, (330, 268, 212, 160), (J[7], J[6], J[5], J[4]), 3, 1.06)
    for i in range(len(D)-2, -1, -1):
        s += roche(D[i], D[i+1], 11+i)+(cadre(D[i], 31+i) if i else '')
        if i in (1, 4): z = D[i]; s += g('', halo(FX+6, FY-z*386, (150*z, 104*z, 66*z), (J[4], J[3], J[2]), i), .5)+trait([(FX+4, FY-z*500), (FX+6, FY-z*430)], 5*z, 5*z, NUIT)+lampe(FX+6, FY-z*430, round(1.3*z, 2), False)
    # la vague : des murs d'eau de plus en plus proches
    for i, (y, a, x0, x1, c) in enumerate(((500, 40, 390, 690, '#4b626c'), (560, 70, 320, 780, '#3f555f'), (650, 90, 210, 890, '#344852'), (770, 96, 60, 1040, '#293b44'), (930, 90, -80, 1160, '#1f2e36'), (1120, 80, -120, 1200, '#16232a'))):
        f = lambda u: y-a*(.55*math.sin(u*2.3+i*2.1)+.45*math.sin(u*5.6+i))*.8; n = 60; L = [(x0+(x1-x0)*j/n, f(j/n*math.pi)) for j in range(n+1)]; P_ = L+[(x1+60, 1420), (x0-60, 1420)]
        s += p(poly(P_), c); k = .4+i*.24
        e = [(8+7*math.sin(j*.9+i)+5*math.sin(j*2.1+i*3)+r.uniform(-3, 3))*k for j in range(n+1)]; s += p(poly(lissage([(x, v-2*k) for x, v in L]+[(x, v+max(2, q)) for (x, v), q in list(zip(L, e))[::-1]], 3)), N[2])+p(poly(lissage([(x, v-3*k) for x, v in L]+[(x, v+max(1, q*.42)) for (x, v), q in list(zip(L, e))[::-1]], 3)), N[1])
        for _ in range(60): j = r.randint(0, n); x, v = L[j]; q = r.uniform(2, 9)*k; s += S(galet(x+r.uniform(-8, 8), v+r.uniform(-9, 12)*k, q*1.5, q*.8, r, .25, 7), N[1] if r.random() < .6 else N[2], n=3)
        for _ in range(26): j = r.randint(2, n-4); x, v = L[j]; l = r.uniform(40, 150)*k; d = r.uniform(18, 120)*k; s += trait(courbe([(x, v+d*.3), (x+l*.4, v+d*.75), (x+l, v+d)], 4), 5*k, 1, teinte(c, N[1], r.uniform(.12, .4)))
        for _ in range(12): j = r.randint(0, n); x, v = L[j]; q = r.uniform(2, 6)*k; s += el(round(x+r.uniform(-20, 20)), round(v-r.uniform(10, 90)*k), round(q, 1), round(q*1.2, 1), N[0], op=.85)
        if i == 2: s += g('translate(560 690) rotate(-17)', p('M-80 -36H80L62 40H-62Z', NUIT)+trait([(-84, -36), (84, -36)], 10, 10, NUIT)+trait([(-80, -40), (80, -40)], 3, 3, J[3])+el(-38, 46, 15, 15, NUIT)+el(38, 46, 15, 15, NUIT))
        if i == 4: s += g('translate(250 1010) rotate(24)', g('', halo(0, 30, (120, 80, 48), (J[4], J[3], J[2]), 4), .42)+lampe(0, 0, 1.0, False))+g('translate(800 1056) rotate(-12)', p('M-120 -10H110V10H-110Z', NUIT)+trait([(-116, -9), (108, -9)], 3, 3, N[2]))
        if i == 3: s += S([(690, 868), (708, 848), (742, 844), (772, 858), (786, 870, 1), (740, 876)], NUIT)+trait(courbe([(694, 864), (710, 848), (742, 844), (770, 857)], 4), 3, 2, N[1])
    return s+cadre(D[0], 77)+nuit(540, 620)


# ------------------------------------------------------------ 33, 34 · dans la roche
PX, PY = 540, 850
def tapi(sens=1, bonnet=False):
    """Quelqu'un d'assis par terre, de profil, les genoux remontés, la tête baissée. Assis en (0, 0). Unité : 60 = assis."""
    C = unary_union([forme([(-15, 0, 1), (-17, -14), (-15, -30), (-8, -42), (2, -44), (8, -36), (4, -20), (8, 0, 1)]), membre([(-6, -7, 8), (22, -29, 6), (27, -4, 4.4)]), forme([(22, -5), (21, 0, 1), (37, 0, 1), (35, -5)]), membre([(-2, -36, 5), (12, -20, 4.2), (25, -25, 3.2)]), membre([(0, -40, 4), (5, -46, 4)])]); T_ = rotate(place(tete_('bonnet' if bonnet else 'casquette'), 9, -53, .72), 18, origin=(9, -53)); return scale(fondu(C, .6), sens, 1, origin=(0, 0)), scale(T_, sens, 1, origin=(0, 0))
def poche(jour=False):
    r = random.Random(330); s = fond('#06090b'); lx, ly = PX, PY+10; trou = forme([(256, 884), (276, 806), (352, 742), (462, 716), (560, 694), (664, 724), (768, 764), (822, 846), (812, 930), (740, 986), (560, 1004), (380, 990), (284, 950)]); puits = forme([(492, -40, 1), (590, -40, 1), (584, 180), (598, 420), (582, 640), (600, 760, 1), (486, 760, 1), (500, 600), (488, 380), (500, 160)])
    libre = trou.union(puits) if jour else trou; L_ = LineString([(540, -20), (540, 780)])
    niv = (lambda x, y: 5.6+min(math.hypot(x-lx, (y-ly)*1.0)/170, L_.distance(Point(x, y))/74+1.2)) if jour else (lambda x, y: 6.1+math.hypot(x-lx, y-ly)/125)
    s += eclats(semis(r, -120, -120, 1200, 1500, 74, .8), niv, r, lx, ly, vif=.6, ech=.9)
    s += G_(libre.buffer(15), '#06090b')+G_(libre, J[8] if not jour else J[7])
    d = chem(libre); a = ''
    if jour: a += p(poly([(500, -40), (584, -40), (590, 720), (720, 1010), (380, 1010), (494, 720)]), J[4])+p(poly([(512, -40), (572, -40), (574, 720), (650, 1010), (440, 1010), (508, 720)]), J[2])+p(poly([(524, -40), (560, -40), (562, 720), (600, 1010), (490, 1010), (520, 720)]), J[0])
    else: a += halo(lx, ly+20, (236, 170, 108, 60), (J[7], J[6], J[5], J[4]), 5, .8)
    s += clip(d, a+clip('M0 926H1080V1100H0Z', p('M0 926H1080V1100H0Z', '#16232a')))
    # le rebord, l'eau
    R_ = forme([(262, 906), (340, 896), (470, 902), (600, 898), (730, 906), (820, 900), (820, 930), (700, 936), (540, 930), (400, 938), (268, 928)]); s += clip(d, G_(R_, NUIT)+trait(courbe([(262, 906), (340, 896), (470, 902), (600, 898), (730, 906), (820, 900)], 6), 4, 4, J[3] if not jour else J[1]))
    for _ in range(46): x, y = r.uniform(290, 780), r.uniform(944, 998); l = r.uniform(16, 80); s += clip(d, trait([(x, y), (x+l, y)], 3.4, 1.4, (J[3] if not jour else J[1]) if abs(x+l/2-540) < 100 else N[4], .75))
    return s, d
def p33():
    """Presque tout est noir. Au milieu de la roche, une poche ; eux deux, une lampe. Pour animer : la lampe faiblit, l'eau tremble, des jours passent : la lumière baisse et remonte."""
    s, d = poche(); e = 1.25
    for x, sg, b in ((440, 1, True), (646, -1, False)):
        C, T_ = tapi(sg, b); C, T_ = place(C, x, 902, e), place(T_, x, 902, e); s += G_(C, NUIT)+lisere(C, sg*2.4, -1, J[3])+G_(T_, J[3] if b else NUIT)+lisere(T_, sg*2.2, -1, J[1] if b else J[3])
    return s+g('', halo(540, 880, (62, 42, 26), (J[4], J[3], J[2]), 3), .5)+lampe(540, 862, .58, False)+nuit(540, 830, op=.34)
def p34():
    """Même cadre. Un trou de jour, une échelle. Il est seul debout, les cheveux blancs ; à sa place à elle, il ne reste que son bonnet, posé près de la lampe éteinte. Pour animer : la lumière descend dans le trou et l'atteint."""
    s, d = poche(True); r = random.Random(3)
    for x in (560, 588): s += trait([(x-6, -40), (x+20, 900)], 6, 8, NUIT)
    for i in range(27): y = -20+i*34.5; q = (y+40)/940; s += trait([(554+26*q, y), (582+26*q, y)], 5, 5, NUIT)
    P_ = place(orateur((14, 6), (-14, -6)), 676, 903, 1.12); nu = P_.difference(box(630, 700, 720, 806)); T_ = place(forme([(0, -18), (8, -16), (11, -7), (9, 3), (0, 6), (-9, 3), (-11, -7), (-8, -16)]), 676, 802, .78)
    s += p(poly([(664, 904), (690, 904), (790, 912), (770, 916)]), NUIT, op=.6)+G_(nu, NUIT)+lisere(nu, -3, -1, J[1])+G_(T_, N[0])+lisere(T_, -3, -1, '#ffffff')+trait([(672, 790), (671, 802)], 2, 1, N[2])+trait([(680, 788), (681, 801)], 2, 1, N[2])
    s += S([(404, 901, 1), (408, 886), (424, 879), (440, 886), (446, 901, 1), (426, 898)], J[2])+trait(courbe([(408, 888), (424, 880), (440, 887)], 5), 3.4, 2.4, J[0])+trait(courbe([(444, 900), (456, 896), (466, 902)], 4), 3, 1.4, J[2])+g('translate(352 868)', lampe(0, 0, .5, False).replace(J[2], N[5]).replace(J[0], N[4]))
    return s+nuit(540, 640, op=.26)


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or [21, *range(26, 35)]): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
