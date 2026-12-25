"""Germinal en jaune, plans repris : 21, 26 à 31, 40. Une idée par image, un objet qu'on reconnaît tout de suite. python3 livres/12-zola-germinal/affiche/repris.py [numéros] → out/germinal-jaune"""
from germinal import *


# ------------------------------------------------------------ 21 · la même foule, et ses ombres sur le mur
def leve(r, k, x, y, p_leve=1.):
    """Quelqu'un de dos, un bras levé (ou deux) : poing ou main plate, sans doigts dessinés."""
    g_ = r.choice(GENRES[:10]); T_, C_ = de_dos_(g_, r); L = [T_, C_]
    if r.random() < p_leve:
        for sg in ((-1, 1) if r.random() < .16 else (r.choice((-1, 1)),)):
            a1, a2 = r.uniform(140, 166), r.uniform(166, 194); h = (sg*18+30*math.sin(math.radians(sg*a1))+33*math.sin(math.radians(sg*a2)), 27+30*math.cos(math.radians(a1))+33*math.cos(math.radians(a2))); L.append(membre([(sg*18, 28, 8), (sg*18+30*math.sin(math.radians(sg*a1)), 27+30*math.cos(math.radians(a1)), 6.4), (*h, 4.2)])); d = sg*(a2-180)
            M_ = forme([(-3.6, 5), (-5.4, 0), (-5.2, -5), (-2, -7), (3, -6.8), (5.4, -4), (5, 1), (3.4, 5)]) if r.random() < .55 else forme([(-3.4, 5), (-4.8, -1), (-8, -5), (-6.6, -7), (-3.6, -5), (-3.4, -13), (0, -15), (3.4, -13), (4.6, -4), (3.4, 5)])
            L.append(translate(rotate(scale(M_, 1.25, 1.2, origin=(0, 0)), -d, origin=(0, 0)), *h))
    return place(fondu(unary_union(L), .5), x, y, k)
def p21():
    """Le mur du plan 11. Au premier plan, une foule de dos, les poings et les mains levés ; sur le mur, leurs ombres, bien plus grandes. Étienne, tout petit, est pris entre les deux. Pour animer : chaque silhouette est d'un seul morceau et monte ou descend ; les ombres font pareil, un peu en retard."""
    r = random.Random(212); s = fond(NUIT)+briques(-20, -10, 1100, 900, lambda x, y: 1.9+math.hypot(x-540, (y-640)*.80)/150, 31, h=34, l=82); o = ''
    for y, k, n, op, creux in ((560, 3.3, 7, .42, 0), (800, 4.8, 5, .80, 250)):
        L = []
        for i in range(n):
            x = 540+(i-(n-1)/2)*1240/n+r.uniform(-24, 24); d = x-540
            if abs(d) < creux: x = 540+math.copysign(creux+20, d or 1)
            L.append(leve(r, k*r.uniform(.94, 1.06), x, y+r.uniform(-26, 26), .8).intersection(box(-200, -200, 1300, 900)))
        U = unary_union(L); o += G_(U.buffer(7), NUIT, op*.35)+G_(U, NUIT, op)
    s += clip('M-20 -20H1100V884H-20Z', o)+p('M-20 884H1100V1400H-20Z', J[9])+trait([(-20, 884), (1100, 884)], 5, 5, J[4])+S(galet(540, 903, 180, 22, r, .06, 14), J[6])+S(galet(540, 900, 105, 13, r, .06, 14), J[4])
    F = place(orateur((14, 8), (-14, -8)), 540, 893, 1.0); s += el(540, 894, 26, 4, NUIT, op=.6)+G_(F, NUIT)
    for i in range(6):
        k = 1.0+i*.32; y = 1030+i*46+i*i*9; n = round(13-i*1.5)
        for j in range(n): H = leve(r, k*r.uniform(.95, 1.05), 540+(j-(n-1)/2)*1230/n+r.uniform(-13, 13), y+r.uniform(-9, 9), .62); x = (H.bounds[0]+H.bounds[2])/2; s += G_(H, NUIT)+lisere(H, max(-2.8, min(2.8, (540-x)/90))*(.6+k*.4), -2.0*(.6+k*.4), lum(1.8+abs(x-540)/250+i*.42))
    return s+nuit(540, 640)+poussiere(30, 200, 120, 880, 860, 5)


# ------------------------------------------------------------ 26 · il leur barre la route
def p26():
    """La route sous la neige, avant le jour. Au milieu, un homme, les bras écartés : on ne passe pas. Son ombre vient jusqu'à leurs pieds. Pour animer : il ouvre les bras, son ombre fait le même geste, les deux lampes s'arrêtent."""
    M.ton('jaune'); r = random.Random(262); H0 = 640; vy = H0-20; s = M.ciel(r=0, bas=H0)+halo(540, H0-30, (450, 335, 230, 140), ('#28353a', '#3e4634', '#6d6e33', '#b0aa3c'), 5, .92)+pays2(H0+3, 26, vide=(380, 700))
    s += dune(lambda x: H0+3+3*math.sin(x/90), 1420, teinte(N[4], N[5], .55), r, grain=280, amp=1.); w = lambda y: .62*(y-vy)
    s += p(poly([(540-w(y)-7*math.sin(y/37), y) for y in range(H0+4, 1421, 12)]+[(540+w(y)+7*math.sin(y/29), y) for y in range(1420, H0+3, -12)]), J[7])+clip(f'M0 {H0+4}H1080V1400H0Z', g('', halo(540, H0+30, (330, 220, 120), (J[6], J[5], J[4]), 7, .85), .6))
    for _ in range(260): y = H0+10+r.random()**1.4*760; k = (y-vy)/500; x = 540+r.uniform(-1, 1)*w(y)*.92; s += S(galet(x, y, r.uniform(8, 20)*k+1, r.uniform(3, 6)*k+.6, r, .16, 7), J[r.choice((6, 8, 8, 9))], .7, n=3)
    for sg in (-1, 1):                                                       # la neige rejetée sur les bords, les poteaux et leurs fils
        for _ in range(120): y = H0+8+r.random()**1.3*760; k = (y-vy)/500; a = r.uniform(8, 34)*k; x = 540+sg*(w(y)+r.uniform(-.4, 1.1)*a); s += S(galet(x, y, a, a*r.uniform(.22, .36), r, .24, 8), teinte(N[4], (N[3], N[5])[r.random() < .4], r.uniform(.3, .9)), .8, n=4)
        P_ = [(540+sg*(y-vy)*1.02, y, (y-vy)*2.3) for y in (H0+16, H0+34, H0+64, H0+118, H0+215, H0+390)]
        for x, b, h in P_: s += trait([(x, b), (x+sg*h*.01, b-h)], h*.050, h*.036, NUIT)+trait([(x-h*.13, b-h*.93), (x+h*.13, b-h*.93)], h*.026, h*.026, NUIT)+trait([(x-h*.09, b-h*.82), (x+h*.09, b-h*.82)], h*.022, h*.022, NUIT)+trait([(x-sg*h*.02, b), (x-sg*h*.012, b-h)], h*.010, h*.008, J[5])
        for (x, b, h), (u, d, q) in zip(P_, P_[1:]):
            for f in (-.12, .12): s += trait([(mix(x+h*f, u+q*f, t), mix(b-h*.94, d-q*.94, t)+q*.09*math.sin(math.pi*t)) for t in [i/12 for i in range(13)]], max(1.4, h*.008), max(1.6, q*.008), NUIT)
    # lui : tout petit au fond, mais au milieu ; et son ombre
    X, Y, t = 540, 846, 200; e = t/185; T_ = feutre(); _, C_ = ouvrier('casquette', random.Random(4)); B = unary_union([C_, T_]+[membre([(sg*17, 27, 6.6), (sg*40, 26, 5.2), (sg*62, 21, 3.8), (sg*68, 20, 4.2)]) for sg in (-1, 1)]); H = place(fondu(B, .6), X, Y-164*e, e)
    O = Polygon([(0, 0), (1, 0), (1, 1)]); om = scale(H, 1, -1.72, origin=(X, Y)); f = lambda x, y: (X+(x-X)*(1+(y-Y)/330), y); g_ = [om] if om.geom_type == 'Polygon' else list(om.geoms); om = unary_union([Polygon([f(*c) for c in q.exterior.coords]).buffer(0) for q in g_]); s += G_(om, NUIT, .60)+el(X, Y, 30, 5, NUIT)
    s += G_(H, NUIT)+lisere(H, 0, -3, J[1])
    # eux deux, de dos, au premier plan, leurs lampes au bout du bras
    for x, y, t, c, sg in ((330, 1330, 400, 'casquette', 1), (772, 1322, 350, 'bonnet', -1)):
        e = t/185; T_, C_ = ouvrier(c, random.Random(5)); T_ = tete_(c); C_, T_ = place(C_, x, y-164*e, e), place(T_, x, y-164*e, e); lx, ly = x+sg*31*e, y-82*e; s += S(galet(lx, y-6, 190, 46, r, .05, 16), J[5], .55)+S(galet(lx, y-6, 118, 28, r, .05, 16), J[4], .6)+g('', halo(lx, ly+26, (128, 86, 50), (J[4], J[3], J[2]), int(x)), .42)
        s += G_(C_, NUIT)+lisere(C_, sg*4.6, -2.4, J[3])+G_(T_, J[9] if c == 'casquette' else J[3])+lisere(T_, sg*3.6, -3.6, J[1] if c == 'casquette' else J[0])+lampe(lx, ly-8, .92, False)
    return s+nuit(540, 780, op=.20)+M.flocons(80, 26, c=N[1])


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
    t = 176; e = t/185; X, Y = 540, 876; _, C_ = ouvrier('casquette', random.Random(4)); H = place(fondu(unary_union([C_, feutre(), membre([(17, 28, 6.6), (31, 40, 5.2), (38, 24, 4)]), membre([(-17, 28, 6.6), (-4, 52, 5), (34, 50, 4)])]), .6), X, Y-164*e, e); s += G_(H, NUIT)+lisere(H, 0, -2.6, J[1])
    return s+nuit(540, 600)+M.corbeaux([(170, 300, .7), (240, 250, .55), (130, 390, .5)])


# ------------------------------------------------------------ 28 · le feu, puis les pousses
def flammes(x0, x1, base, h, r, c, pas, haut=lambda x: 1.):
    """Un rideau de flammes : de longues langues qui penchent, de tailles inégales, sur un seul socle."""
    o = ''; x = x0
    while x < x1:
        w = pas*r.uniform(.7, 1.6); H = h*haut(x)*r.uniform(.5, 1.12); q = r.choice((-1, 1))*w*r.uniform(.22, .46); m = 14; G, D = [], []
        for i in range(m+1):                                                  # la langue ondule de plus en plus vers la pointe, et s'amincit
            u = i/m; X = x+q*math.sin(u*4.6+.4)*u**.7+u*w*.22; e = w*.74*(1-u)**.8*(1+.18*math.sin(u*7+x)); Y_ = base+30-(H+30)*u; G.append((X-e, Y_)); D.append((X+e, Y_))
        o += p(poly(G+D[::-1]), c)
        if r.random() < .16 and H > 200: q2 = w*.09; X, Y_ = G[-1][0]+q2, base-H*1.07; o += S([(X-q2, Y_+q2), (X-q2*.5, Y_-q2), (X+q2*.6, Y_-q2*3.6, 1), (X+q2, Y_), (X+q2*.2, Y_+q2*1.6)], c, n=5)
        x += w*.62
    return o
def p28():
    """La mine et la ville brûlent ; devant, dans la terre noire, de jeunes pousses sortent déjà. Ce sont ses mots dans le roman : tout brûler, et un monde meilleur repoussera peut-être. Pour animer : les flammes montent, les toits s'affaissent, les pousses grandissent."""
    M.ton('jaune'); r = random.Random(282); b = 850; s = fond('#0f161a')+halo(540, b-40, (860, 690, 540, 410), (J[9], J[8], J[7], J[6]), 4, .98); dos = lambda x: .50+.62*math.exp(-((x-540)/330)**2)
    for i in range(9): x = 90+i*112+r.uniform(-30, 30); s += trait(courbe([(x, 600), (x+r.uniform(20, 70), 420), (x+r.uniform(-20, 60), 250), (x+r.uniform(60, 160), -40)], 8), 26, 150, '#1a2226' if i % 2 else '#232a28', .5)
    s += flammes(-60, 1150, b, 760, r, J[5], 150, dos)+flammes(-60, 1150, b, 610, r, J[4], 128, dos)+flammes(-40, 1130, b, 450, r, J[3], 104, dos)
    # la ville, la mine, noires devant le feu
    x = -20
    while x < 1100:
        w = r.uniform(52, 92); h = r.uniform(90, 190)*(1 if abs(x+w/2-540) > 230 else .5); a = r.uniform(-5, 5); s += g(f'rotate({a:.1f} {x+w/2:.0f} {b})', p(poly([(x, b+20), (x, b-h), (x+w*.5, b-h-w*.42), (x+w, b-h), (x+w, b+20)]), NUIT)+p(poly([(x+w*.68, b-h-4), (x+w*.68, b-h-w*.5), (x+w*.84, b-h-w*.5), (x+w*.84, b-h+6)]), NUIT)+''.join(S([(x+u*w-6, v, 1), (x+u*w-6, v-17), (x+u*w, v-23), (x+u*w+6, v-17), (x+u*w+6, v, 1)], J[1], n=3) for u in (.25, .52, .78) for v in range(int(b-h+44), b-8, 44) if r.random() < .8)); x += w*r.uniform(.86, 1.02)
    z = .92; s += g(f'rotate(-7 540 {b}) translate({540-540*z:.1f} {b+8-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False).replace(N[1], NUIT).replace(M.T['blanc'], NUIT).replace(M.T['vitre'], J[1]))
    s += flammes(-40, 1130, b+18, 210, r, J[2], 74)+flammes(-40, 1130, b+22, 92, r, J[1], 44)
    for _ in range(130): a = r.uniform(0, 1080); y = b-60-r.random()**.8*760; q = r.uniform(2, 6); s += S(galet(a, y, q, q*1.5, r, .3, 5), J[r.choice((0, 1, 2, 2))], n=2)
    # la terre brûlée, puis les pousses
    s += S([(-20, b+8, 1), (180, b-4), (430, b+12), (700, b-2), (930, b+10), (1100, b, 1), (1100, 1400, 1), (-20, 1400, 1)], '#0a0e10')
    for _ in range(330): y = b+14+r.random()**1.2*520; k = (y-b)/520+.15; x = r.uniform(-20, 1100); a = r.uniform(10, 30)*k; t = 5.0+(y-b)/110+abs(x-540)/330; s += S(galet(x, y, a, a*.5, r, .26, 6), J[9], n=3)+(trait([(x-a*.7, y-a*.36), (x+a*.6, y-a*.38)], 3*k+1, 1, lum(t)) if t < 9 else '')
    P_ = []; y = b+44
    while y < 1390:
        k = (y-b)/540; x = -30+r.uniform(0, 90)*k
        while x < 1110: P_.append((y+r.uniform(-60, 60)*k, x, k)); x += (52+300*k)*r.uniform(.6, 1.5)
        y += 30+150*k
    for y, x, k in sorted(P_): s += S([(x-40*k-4, y+7*k, 1), (x-14*k, y-8*k), (x+16*k, y-9*k), (x+42*k+4, y+7*k, 1)], '#0a0e10')+pousse(x, y, (20+128*k)*r.uniform(.55, 1.15), r, J[3], J[1], 2)
    return s+nuit(540, 760, op=.20)


# ------------------------------------------------------------ 29 · l'ombre qui scie
def scieur(t):
    """De dos, un homme à la bonne taille : chapeau, manteau, les deux mains sur une scie courte, à droite. Pieds en (0, 0). Renvoie (corps, scie)."""
    e = t/185; _, C_ = ouvrier('casquette', random.Random(4)); C = fondu(unary_union([C_, feutre(), membre([(17, 28, 6.8), (36, 44, 5.4), (56, 37, 4)]), membre([(-15, 30, 6.8), (6, 56, 5.4), (52, 41, 4)])]), .7)
    S_ = unary_union([Polygon([(56, 29), (63, 28), (66, 44), (58, 47)]), Polygon([(63, 31), (108, 34), (108, 38)]+[(108-i*3, 38+i*.36+(1.8 if i % 2 else 0)) for i in range(1, 15)]+[(64, 44)])]); f = lambda G: place(G, 0, -164*e, e); return f(C), f(S_)
def p29():
    """Au fond du puits, la nuit. Une lanterne posée sur une poutre ; un homme de dos, et son ombre immense qui scie avec lui. Pour animer : la scie va et vient, l'ombre fait le même geste ; l'eau commence à perler."""
    r = random.Random(290); lx, ly = 250, 1002; s = fond(NUIT); niv = lambda x, y: 1.7+math.hypot((x-lx-110)*.80, (y-ly+110)*.72)/138+abs(x-540)/620; x = -30
    while x < 1100:
        w = (74-abs(x-540)*.062)*r.uniform(.84, 1.12); y = -20-r.uniform(0, 90)
        while y < 1390:
            h = r.uniform(170, 290); n = 5
            for i in range(n): a, c = y+h*i/n, y+h*(i+1)/n; s += p(poly([(x+2, a+(3 if i == 0 else -1)), (x+w-2, a+(3 if i == 0 else -1)), (x+w-2, c), (x+2, c)]), lum(niv(x+w/2, (a+c)/2)+r.uniform(-.25, .25)+((x*7) % 3-1)*.25))
            t = niv(x+w/2, y+h/2)
            if t < 9: s += trait([(x+4, y+5), (x+4, y+h-3)], 2.6, 2.6, lum(t-1))+''.join(trait(courbe([(u := x+r.uniform(8, w-8), v := y+r.uniform(8, h*.5)), (u+r.uniform(-4, 4), v+h*.2), (u+r.uniform(-3, 3), v+h*.42)], 3), 2.6, 1, lum(t+1.4)) for _ in range(3))
            y += h
        x += w
    cercles = ''
    for y in (120, 420, 720): A = [(x, y+20*math.sin(math.pi*(x+20)/1120)) for x in range(-20, 1111, 14)]; cercles += trait(A, 30, 30, NUIT)+''.join(trait([(x, q-11), (x+15, q-11)], 3.4, 3.4, lum(niv(x, q)-.6)) for x, q in A if niv(x, q) < 10)+''.join(el(x, round(q), 5, 5, lum(niv(x, q)+.6)) for x, q in A[3::7])
    s += cercles; sol = 1090
    # l'ombre, puis l'entaille, longue, qui fait déjà le tour
    C, L_ = scieur(300); f = lambda G, k, X: translate(scale(G, k, k, origin=(0, 0)), X, sol+40); O = f(unary_union([C, L_]), 2.35, 452); s += clip(f'M-20 -20H1100V{sol}H-20Z', G_(O.buffer(12), NUIT, .25)+G_(O, NUIT, .66))
    X = 470; e = 300/185; ye = sol-164*e+36*e; xe = X+88*e; s += trait([(xe, ye), (820, ye-6), (1100, ye+4)], 12, 8, NUIT)+trait([(xe, ye+8), (820, ye+2), (1100, ye+11)], 3.4, 2, J[1])
    for x in range(int(xe)+24, 1080, 31): h = r.uniform(24, 210); s += trait([(x, ye+4), (x+r.uniform(-2, 2), ye+h)], 5, 2, N[1], .85)+S([(x, ye+h-8, 1), (x-5, ye+h+5), (x, ye+h+12), (x+6, ye+h+5)], N[0], n=4)
    # la poutre, la lanterne, lui
    s += p(f'M-20 {sol+30}H1100V1400H-20Z', NUIT)+trait([(-20, sol+18), (1100, sol+10)], 52, 48, NUIT)+trait([(-20, sol-6), (1100, sol-13)], 5, 4, J[3])+trait([(60, sol-6), (560, sol-9)], 5, 5, J[1])
    s += clip(f'M0 0H1080V{sol-6}H0Z', g('', halo(lx, ly+34, (150, 100, 58), (J[3], J[2], J[1]), 4), .42))+lampe(lx, ly-14, 1.35, False)
    C, L_ = translate(C, X, sol-8), translate(L_, X, sol-8); s += G_(L_, N[2])+lisere(L_, 0, -3, N[0])+G_(C, NUIT)+lisere(C, -4.4, -2, J[1])
    for _ in range(46): x = xe-30+r.uniform(-20, 40); y = ye+10+r.random()*(sol-ye-20); s += el(round(x), round(y), 2.6, 2, J[1])
    for x in (930, 960): s += trait([(x, -20), (x+3, 1400)], 8, 8, NUIT)
    return s+nuit(470, 720, op=.26)


# ------------------------------------------------------------ 30 · la paroi
def p30():
    """La même paroi, vue par la tranche. D'un côté le puits, de l'autre toute l'eau. L'entaille est là, et l'eau pousse. Pour animer : les pièces de bois glissent un peu vers la gauche, l'eau gicle, l'ombre du fond avance."""
    r = random.Random(301); xm = 372; s = fond('#101b21')
    for i, (d, c) in enumerate(((0, '#50666f'), (120, '#425863'), (250, '#354a55'), (390, '#293c46'), (540, '#1e2e37'))):              # l'eau : de grandes nappes qui viennent s'écraser contre le bois
        s += p(poly(lissage([(xm+80+d*.9, -40, 1), (xm+150+d+40*math.sin(i), 160), (xm+90+d+20*math.cos(i*2), 420), (xm+60+d*.72, 690), (xm+110+d+30*math.sin(i*3), 960), (xm+80+d, 1200), (xm+140+d, 1420, 1), (1120, 1420, 1), (1120, -40, 1)], 8)), c)
    s = fond('#50666f')+s[len(fond('#101b21')):]
    for i in range(20):                                                      # des filets qui convergent tous vers l'entaille
        a = -1.0+2.0*(i+r.uniform(.1, .9))/20; D_ = r.uniform(520, 1000); d0 = r.uniform(40, 330); b = r.uniform(-.30, .30); x0, y0 = xm+118, 698; A = [(x0+d*math.cos(a+b*(d/D_)), y0+d*math.sin(a+b*(d/D_))) for d in [d0+(D_-d0)*u/26 for u in range(27)]]; m = [(4+9*r.random())*math.sin(math.pi*u/26)**.8+.6 for u in range(27)]; c = N[1] if i % 3 else '#0f1a20'; s += p(poly([(x, y-w/2) for (x, y), w in zip(A, m)]+[(x, y+w/2) for (x, y), w in list(zip(A, m))[::-1]]), c, op=.11 if i % 3 else .20)
    for _ in range(80): x, y, q = r.uniform(xm+130, 1080), r.uniform(0, 1360), r.uniform(3, 11); s += el(round(x), round(y), round(q, 1), round(q, 1), 'none', N[1], 2.2, .5)
    s += p(f'M-20 -20H{xm-60}V1420H-20Z', '#080c0e')+clip(f'M-20 -20H{xm-40}V1420H-20Z', halo(150, 690, (420, 310, 210, 120), (J[9], J[8], J[7], J[6]), 4, 1.1))
    # les pièces de bois, vues en bout
    h = 196; y = -90; j = 0
    while y < 1400:
        f = -46*math.exp(-((y+h/2-700)/190)**2); P_ = lissage([(xm-68+f, y+8), (xm+f, y+4), (xm+96+f, y+8), (xm+101+f, y+h/2), (xm+97+f, y+h-6), (xm+f, y+h-3), (xm-66+f, y+h-7), (xm-71+f, y+h/2)], 5); t = 3.0+abs(y+h/2-700)/170; s += p(poly([(xm-76+f, y), (xm+108+f, y), (xm+108+f, y+h), (xm-76+f, y+h)]), NUIT)+p(poly(P_), lum(t+1)); C = clip(poly(P_), ''.join(S(galet(xm+14+f+r.uniform(-12, 12), y+h/2, a, a*1.05, r, .05, 12), lum(t+(1.1 if i % 2 else -.1))) for i, a in enumerate((104, 86, 69, 53, 38, 24, 11)))+trait(courbe([(xm+14+f, y+h/2), (xm-20+f, y+h/2+30), (xm-60+f, y+h/2+38)], 5), 5, 9, NUIT)); s += C+trait([(xm-66+f, y+14), (xm-68+f, y+h-14)], 6, 6, lum(max(0, t-2.2))); y += h; j += 1
    # l'entaille : entre deux pièces, presque de part en part
    yk = -90+196*4; f = -40; s += p(poly([(xm-90+f, yk-15), (xm+74+f, yk-8), (xm+118+f, yk-1), (xm+74+f, yk+8), (xm-90+f, yk+16)]), NUIT)+p(poly([(xm+130+f, yk-4), (xm-80+f, yk-9), (xm-80+f, yk+9), (xm+130+f, yk+4)]), N[1])
    for a, w_, op in ((0, 20, .95), (26, 10, .8), (-26, 10, .8), (52, 7, .6), (-46, 6, .6)): A = [(xm-76+f-u*330, yk+a*u+u*u*(520+a*3)) for u in [i/18 for i in range(19)]]; s += trait(A, w_*.7, w_*2.4, N[1] if a else N[0], op)
    for _ in range(90): u = r.random(); x = xm-80+f-u*330+r.uniform(-20, 20); y = yk+u*u*520+r.uniform(-60, 90)*u; q = r.uniform(2.4, 8); s += S(galet(x, y, q, q*1.2, r, .2, 7), N[0], .9, n=3) if x < xm-90+f else ''
    return s+nuit(500, 700, op=.22)


# ------------------------------------------------------------ 31 · il descend quand même
def p31():
    """Penché au-dessus du puits. La cage s'enfonce, toute petite, avec sa lampe ; l'eau coule déjà le long du bois. Pour animer : la cage rapetisse et la lumière descend avec elle, le reste devient noir."""
    r = random.Random(311); cx, cy = 540, 660; s = fond(NUIT); K = [1050, 860, 706, 580, 478, 396, 330, 276, 232]
    P = lambda R_, a: (cx+R_*math.cos(a)+(1050-R_)*.012, cy+R_*1.02*math.sin(a)); n = 16
    for i, (R0, R1) in enumerate(zip(K, K[1:])):
        t = 9.4-i*.95; off = (i % 2)*math.pi/n; s += p(poly([P(R0, math.tau*j/60) for j in range(60)]), NUIT)
        for j in range(n):
            a, b = off+j*math.tau/n+.012, off+(j+1)*math.tau/n-.012; m = 5; q = [P(R0*.985, a+(b-a)*u/m) for u in range(m+1)]+[P(R1*1.02, b-(b-a)*u/m) for u in range(m+1)]; v = t+r.uniform(-.5, .5)+.5*math.sin(j*1.3+i); s += p(poly(q), lum(v))+trait([P(R1*1.035, a+(b-a)*u/m) for u in range(m+1)], max(2, R1*.010), max(2, R1*.010), lum(v-1.5))
            for _ in range(3): u = r.uniform(R1*1.06, R0*.96); aa = r.uniform(a, b-.08); s += trait([P(u, aa+.02*w) for w in range(5)], 3, 1, lum(v+1.2))
    s += p(poly([P(K[-1], math.tau*j/60) for j in range(60)]), J[1])+p(onde(cx+10, cy, 232, 236, 3, .012), J[2])+halo(cx+10, cy, (190, 150), (J[1], J[0]), 5)
    for a in (.55, 1.9, 2.35, 3.75, 4.9, 5.7):                                # l'eau, le long du bois
        A = [P(R_, a+.02*math.sin(R_/60)) for R_ in range(1040, 236, -40)]; s += trait(A, 20, 4, N[2], .55)+trait(A, 7, 1.6, N[0], .7)
        for _ in range(8): R_ = r.uniform(260, 800); x, y = P(R_, a+r.uniform(-.05, .05)); q = R_/105; s += S(galet(x, y, q, q*1.1, r, .2, 7), N[0], .85, n=3)
    for a in (0, math.pi/2, math.pi, 3*math.pi/2): s += trait([P(1040, a+.02), P(238, a+.02)], 40, 9, NUIT)+trait([P(1040, a+.034), P(238, a+.034)], 6, 2, J[4])
    # la cage, vue de dessus : quatre têtes, une lampe, le câble qui remonte vers nous
    x, y, q = cx+10, cy, 118; s += p(poly([(x-q-9, y-q-9), (x+q+9, y-q-9), (x+q+9, y+q+9), (x-q-9, y+q+9)]), NUIT)+p(poly([(x-q, y-q), (x+q, y-q), (x+q, y+q), (x-q, y+q)]), J[3])+S(galet(x, y, 92, 88, r, .06, 12), J[1])
    for u, v, a, g_ in ((-58, -54, 135, 'casquette'), (60, -52, 225, 'tresse'), (-56, 58, 45, 'casquette'), (58, 58, -45, 'casquette')):
        f = lambda G: translate(rotate(scale(G, 1.5, 1.5, origin=(0, 0)), a, origin=(0, 0)), x+u, y+v); C_, T_ = f(forme([(-27, 3), (-22, -8), (-8, -11), (8, -11), (22, -8), (27, 3), (20, 13), (0, 16), (-20, 13)])), f(forme([(0, -14), (9, -11), (12, 0), (8, 9), (0, 12), (-8, 9), (-12, 0), (-9, -11)]).union(forme([(-9, -9), (-6, -17), (0, -19), (6, -17), (9, -9)]) if g_ == 'casquette' else Point(0, 9).buffer(5)))
        sx, sy = (3 if u < 0 else -3), (3 if v < 0 else -3); s += G_(C_, NUIT)+lisere(C_, sx, sy, J[2])+G_(T_, J[2] if g_ == 'tresse' else J[8])+lisere(T_, sx, sy, J[0])
    s += el(x, y, 17, 17, NUIT)+el(x, y, 11, 11, '#ffffff')+trait([(x-q, y-q), (x+q, y+q)], 9, 9, NUIT, .9)+trait([(x+q, y-q), (x-q, y+q)], 9, 9, NUIT, .9)+el(x, y, 13, 13, NUIT)+trait([(x, y), (x+36, y-300), (x+98, -40)], 9, 40, NUIT)+trait([(x-2, y-10), (x+29, y-300), (x+84, -40)], 2.4, 8, J[4])
    return s+nuit(550, 660, op=.24)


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
