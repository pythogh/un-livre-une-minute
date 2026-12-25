"""Germinal en jaune, plans 35 à 41 : la roue repart, puis le printemps. Le vert arrive au 36. python3 livres/12-zola-germinal/affiche/germinal.py [numéros] → out/germinal-jaune"""
from anarchiste import *
V = ['#eef0c4', '#cfd96c', '#a6b944', '#7c9440', '#56723b', '#3a5636', '#283f31', '#1a2b27', '#111b1b']      # du bourgeon à la terre
TERRE = ['#3a3a2b', '#2a2c25', '#1e2221', '#14191a']
def vert(): M.ton('jaune', ciel='#22403f', n1='#1a3233', n2='#2c4f49', n3='#3c6457', anneaux=('#45603b', '#74843a', '#a9ae3e'), soleil='#e0d957', loin='#25443f', entre='#1b3531', moyen='#152825', pan='#17231f', blanc=V[1], neige=0)


# ------------------------------------------------------------ 35 · la roue repart
def vu(x, y, a, k, r, lx=-.5, ly=.86):
    """Quelqu'un vu du dessus, tourné vers a, avec son ombre longue."""
    L = 62*k; return S([(x-6*k, y), (x+lx*L*.5-6*k, y+ly*L*.5), (x+lx*L-4*k, y+ly*L), (x+lx*L*1.12, y+ly*L*1.12), (x+lx*L+4*k, y+ly*L), (x+lx*L*.5+6*k, y+ly*L*.5), (x+6*k, y)], NUIT, .58, n=3)+g(f'translate({x:.1f} {y:.1f}) rotate({math.degrees(a)+90:.0f}) scale({k:.2f})', S([(-11, 1), (-9, -4), (0, -5.4), (9, -4), (11, 1), (8, 5), (0, 6), (-8, 5)], NUIT, n=4)+S(galet(0, .4, 5.6, 5.8, r, .08, 7), J[8], n=4)+S([(-4, -1.6), (0, -4.6), (4, -1.6), (0, -2.4)], N[2], n=3))
def p35():
    """Du haut de la tour. La grande roue tourne à nouveau, tout près ; en bas, minuscules, deux files rentrent dans le noir de la porte. Pour animer : la roue tourne, les files avancent."""
    r = random.Random(350); s = fond(N[4])
    for _ in range(380): x, y = r.uniform(-60, 1140), r.uniform(-40, 1400); a = r.uniform(30, 120); s += S(galet(x, y, a, a*r.uniform(.24, .5), r, .24, 9), teinte(N[4], (N[2], N[5], N[6])[r.choice((0, 1, 1, 2))], r.uniform(.12, .44)), .75, n=4)
    for _ in range(60): x, y = r.uniform(-20, 1100), r.uniform(330, 1380); a = r.uniform(18, 70); s += S(galet(x, y, a, a*.42, r, .26, 9), J[9], r.uniform(.4, .8), n=5)          # la neige fond : la terre revient
    F = [courbe([(-60, 1010), (120, 900), (300, 860), (440, 720), (520, 520), (560, 330)], 12), courbe([(1140, 800), (980, 860), (820, 800), (720, 640), (640, 480), (590, 330)], 12)]
    for A in F: s += trait(A, 84, 60, N[2], .55)+trait(A, 56, 40, N[1], .38)
    # le toit de la mine, sa porte
    s += p(poly([(150, 60), (960, 40), (880, 420), (60, 440)]), NUIT, op=.55)+p(poly([(170, -20), (980, -20), (980, 268), (170, 282)]), NUIT)+p(poly([(180, -20), (970, -20), (970, 120), (180, 130)]), N[3])+p(poly([(180, 138), (970, 128), (970, 258), (180, 272)]), N[5])
    for _ in range(120): x, y = r.uniform(190, 900), r.uniform(0, 250); s += trait([(x, y), (x+r.uniform(12, 50), y)], 3, 1, teinte(N[4], N[1] if r.random() < .5 else N[6], .5)) if abs(y-130) > 10 else ''
    s += p(poly([(500, 200), (650, 198), (660, 312), (490, 314)]), J[10])+p(poly([(512, 286), (640, 285), (700, 410), (452, 412)]), J[3], op=.34)+p(poly([(512, 286), (640, 285), (664, 352), (488, 353)]), J[1], op=.55)+trait([(506, 284), (646, 283)], 7, 7, J[1])
    for u in (230, 300, 370, 780, 850, 920): s += p(poly([(u-8, 270), (u+8, 270), (u+14, 292), (u-14, 292)]), J[2], op=.7)
    P_ = []
    for A in F:
        n = 0; d = 0
        for (x, y), (u, v) in zip(A, A[1:]):
            L = math.hypot(u-x, v-y); 
            while n < d+L:
                q = (n-d)/L; k = 1.45+(y-330)/800; P_.append((x+(u-x)*q+r.uniform(-7, 7), y+(v-y)*q+r.uniform(-4, 4), math.atan2(v-y, u-x)+r.uniform(-.2, .2), k)); n += 27*k*r.uniform(.85, 1.2)
            d += L
    for x, y, a, k in sorted(P_, key=lambda q: q[1]): s += vu(x, y, a, k, r)
    # la roue, énorme, coupée par le cadre
    cx, cy, R_ = 300, 1470, 640; J_ = lambda q: [(cx+q*math.cos(i/90*math.tau), cy+q*.96*math.sin(i/90*math.tau)) for i in range(90)]
    ro = ''
    for i in range(16): a = i*math.tau/16+.1; ro += trait([(cx+60*math.cos(a), cy+60*math.sin(a)), (cx+(R_-30)*math.cos(a), cy+(R_-30)*.96*math.sin(a))], 28, 20, NUIT)+trait([(cx+60*math.cos(a)+7, cy+60*math.sin(a)-6), (cx+(R_-40)*math.cos(a)+6, cy+(R_-40)*.96*math.sin(a)-5)], 3.4, 3.4, J[4])
    W_ = Polygon(J_(R_)).difference(Polygon(J_(R_-62))); s += g('translate(-34 40)', G_(W_, NUIT, .42))+ro+G_(W_, NUIT)+G_(Polygon(J_(R_-3)).difference(Polygon(J_(R_-11))), J[1])+G_(Polygon(J_(R_-26)).difference(Polygon(J_(R_-31))), J[5])+G_(Polygon(J_(R_-60)).difference(Polygon(J_(R_-65))), J[3])
    for q, a, b in ((R_+20, -2.0, -1.45), (R_+38, -1.7, -.95), (R_-90, -1.75, -1.3), (R_-120, -1.2, -.7), (R_+22, -.9, -.5)): s += trait([(cx+q*math.cos(a+(b-a)*i/24), cy+q*.96*math.sin(a+(b-a)*i/24)) for i in range(25)], 7, 1, N[1], .55)
    for i in range(40): a = -math.pi*i/40; s += el(round(cx+(R_-44)*math.cos(a)), round(cy+(R_-44)*.96*math.sin(a)), 5, 5, J[5])
    return s+trait([(cx+R_*math.cos(-1.0), cy+R_*.96*math.sin(-1.0)), (930, 560), (1120, 60)], 9, 7, NUIT)+nuit(560, 560)


# ------------------------------------------------------------ 36 · le printemps
def herbe(x, y, h, r, c, n=5): return ''.join(trait(courbe([(x+(d := r.uniform(-h*.2, h*.2)), y), (x+d*1.3, y-h*.5), (x+d*2.4+r.uniform(-h*.1, h*.1), y-h*r.uniform(.7, 1.05))], 4), h*.075, 1, c) for _ in range(n))
def nuque(P, k):
    """Les cheveux blancs : l'arrière de la tête, sous la casquette. P marche vers la gauche."""
    x0, y0, x1, y1 = P.bounds; h = y1-y0; T_ = P.intersection(box(x0, y0+h*.075, x1, y0+h*.150)); a, b, c, d = T_.bounds; return G_(T_.intersection(box(a+(c-a)*.52, b, c, d)), '#ffffff')
def pousse(x, y, h, r, c, cl, n=3):
    """Une jeune pousse : une tige qui penche, des feuilles en paires, la dernière encore repliée."""
    b = r.uniform(-.16, .16)*h; A = courbe([(x, y), (x+b*.2, y-h*.45), (x+b, y-h)], 6); o = trait(A, max(1.6, h*.07), max(1, h*.03), c)
    for i in range(n):
        u, v = A[int(len(A)*(.38+.5*i/n))]; l = h*(.40-.07*i)
        for sg in (-1, 1): o += S([(u, v, 1), (u+sg*l*.35, v-l*.52), (u+sg*l, v-l*.66, 1), (u+sg*l*.72, v-l*.10)], cl if sg > 0 else c, n=4)
    u, v = A[-1]; return o+S([(u, v+h*.03, 1), (u-h*.07, v-h*.09), (u+b*.2, v-h*.22, 1), (u+h*.07, v-h*.08)], cl, n=4)
def p36():
    """Un ciel immense, une plaine basse. Le vert, pour la première fois. Étienne, tout petit, s'en va le long des arbres en bourgeons ; la mine est loin derrière. Pour animer : il marche vers la gauche, l'herbe et les bourgeons bougent au vent."""
    vert(); r = random.Random(360); b = 1010; s = M.ciel(r=0, bas=b)+M.disque(700, b-190, 178)+M.nuage(330, 380, 300, 40, M.T['n2'])+M.nuage(820, 520, 260, 30, M.T['n2'])+M.nuage(180, 640, 230, 26, M.T['n3'])
    s += pays2(b+2, 36, vide=(820, 1080)).replace(J[4], V[2]); z = .28; s += g(f'translate({930-540*z:.1f} {b+3-760*z:.1f}) scale({z})', M.mine(ouverte=True))
    for i, (y, c) in enumerate(((b, V[3]), (b+34, V[4]), (b+90, V[5]), (b+190, V[6]))):
        s += S([(-20, y+4, 1)]+[(x, y+(3+i*4)*math.sin(x/(150+i*30)+i*1.7)) for x in range(80, 1080, 100)]+[(1100, y, 1), (1100, 1400, 1), (-20, 1400, 1)], c)
        for _ in range(130): x = r.uniform(-20, 1100); v = y+r.uniform(8, 60+i*40); s += herbe(x, v, 9+i*9, r, teinte(c, V[1] if r.random() < .45 else V[8], r.uniform(.2, .55)), 2)
    s += p(poly([(x, b+26+5*math.sin(x/150)) for x in range(-20, 1111, 14)]+[(x, b+37+5*math.sin(x/150)) for x in range(1110, -21, -14)]), V[1], op=.8)
    for x, h in ((90, 270), (232, 236), (372, 206), (500, 180), (612, 158)):  # des arbres têtards, leurs bourgeons
        w = h*.10; T_ = courbe([(x, b+34), (x+w*.2, b-h*.2), (x-w*.1, b-h*.48)], 6); s += trait(T_, w*1.2, w*1.3, NUIT)+trait([(u+w*.45, v) for u, v in T_], 4, 4, V[1])+S(galet(x, b-h*.5, w*.95, w*.8, r, .1, 9), NUIT)
        for i in range(15):
            a = math.pi*(-.02+1.04*i/14); L = h*r.uniform(.34, .52); q = courbe([(x, b-h*.5), (x+L*.5*math.cos(a)*1.1, b-h*.5-L*.42*math.sin(a)-6), (x+L*math.cos(a)*.86, b-h*.5-L*math.sin(a)*1.02-h*.05)], 6); s += trait(q, h*.022, 1.4, NUIT)
            for j in range(3, 13, 2): u, v = q[min(j, 12)]; k = h*r.uniform(.016, .030); s += S([(u, v+k*.4, 1), (u-k, v-k*.7), (u, v-k*2, 1), (u+k, v-k*.6)], V[r.choice((0, 1, 1, 2))], n=4)
    X, Y = 726, b+32; P_ = place(marcheur(0), X, Y, .95, -1); s += p(poly([(X-10, Y), (X+12, Y), (X-66, Y+46), (X-96, Y+44)]), NUIT, op=.5)+G_(P_, NUIT)+lisere(P_, 1.8, -1, V[0])
    s += nuque(P_, 1.0)
    for _ in range(46): x = r.uniform(-20, 1100); s += pousse(x, r.uniform(1300, 1390), r.uniform(60, 150), r, V[6], V[r.choice((3, 4, 5))]) if r.random() < .6 else herbe(x, 1390, r.uniform(80, 190), r, V[7], 6)
    return s+nuit(600, 800, op=.18)+M.corbeaux([(300, 300, .6), (360, 330, .5), (260, 345, .45)])


# ------------------------------------------------------------ 37, 38 · sous ses pieds
SOUS = [(170, 470), (420, 430), (668, 486), (920, 440), (92, 720), (326, 690), (560, 742), (806, 690), (1000, 760), (210, 980), (456, 1010), (716, 960), (930, 1040), (560, 1240)]
def surface(r, b=262):
    """La bande du haut : le ciel, la plaine verte, lui, tout petit."""
    vert(); s = M.ciel(r=0, bas=b)+halo(700, b-8, (300, 210, 130), (M.T['anneaux'][0], M.T['anneaux'][1], M.T['anneaux'][2]), 4, .72)+pays2(b+2, 37, vide=(800, 1080)).replace(J[4], V[2]); z = .20; s += g(f'translate({930-540*z:.1f} {b+3-760*z:.1f}) scale({z})', M.mine(ouverte=True, fumee=False)); return s
def terre_(b, r):
    f = lambda x: b+4*math.sin(x/70)+2*math.sin(x/23); s = p(poly([(x, f(x)) for x in range(-20, 1111, 10)]+[(1110, 1420), (-20, 1420)]), '#0b1011')
    s += clip(f'M0 {b+6}H1080V1400H0Z', eclats(semis(r, -60, b+44, 1160, 1450, 54, .7), lambda x, y: 8.2+min(1.6, (y-b)/500)-.9*(r.random() < .10), r, 700, b, vif=.6, ech=.8))
    s += p(poly([(x, f(x)) for x in range(-20, 1111, 10)]+[(x, b+44+9*math.sin(x/41)+5*math.sin(x/17)) for x in range(1110, -21, -10)]), TERRE[1])+p(poly([(x, f(x)-3) for x in range(-20, 1111, 10)]+[(x, b+15+4*math.sin(x/29)) for x in range(1110, -21, -10)]), V[3])
    for _ in range(330): x = r.uniform(-10, 1090); s += herbe(x, f(x)+4, r.uniform(9, 20), r, V[r.choice((1, 2, 3, 4))], 2)
    for _ in range(90): x = r.uniform(-10, 1090); l = r.uniform(20, 70); s += trait(courbe([(x, b+14), (x+r.uniform(-9, 9), b+14+l*.5), (x+r.uniform(-16, 16), b+14+l)], 4), 2.4, .8, V[5])
    return s
def lui37(b): P_ = place(marcheur(0), 384, b+2, .78, -1); m = P_.bounds; return G_(P_, NUIT)+lisere(P_, 1.5, -1, V[0])+nuque(P_, .82)
def piqueur(sens=1, leve=True):
    """Un mineur à genoux, le pic levé ou abattu. Genoux en (0, 0). Unité : 60 = accroupi."""
    a = (-30, -76) if leve else (34, -30); return scale(fondu(unary_union([membre([(-4, -22, 8), (12, -14, 6), (2, -2, 4)]), membre([(-6, -22, 8), (-10, -3, 5), (-24, -1, 3.4)]), forme([(-13, -20), (-12, -36), (-4, -50), (6, -52), (11, -44), (7, -30), (4, -18)]), membre([(3, -48, 5), (15, -58, 4), (6, -70, 3.2)] if leve else [(3, -46, 5), (18, -42, 4), (27, -34, 3.2)]), place(tete_('casquette'), 11, -61, .62)]), .5), sens, 1, origin=(0, 0)), sens
def p37():
    """En haut, une bande de printemps et lui. Dessous, dans le noir, quatorze trous de lumière : on tape. Pour animer : chaque trou s'allume à chaque coup, l'un après l'autre."""
    r = random.Random(370); b = 262; s = surface(r)+terre_(b, r)+lui37(b)
    for i, (x, y) in enumerate(SOUS):
        sg = 1 if i % 2 else -1; R_ = r.uniform(74, 90); q = lissage(galet(x, y, R_*1.12, R_*.82, r, .13, 11), 6); d = poly(q); G = Polygon(q).buffer(0); s += G_(G.buffer(11), '#0b1011')+p(d, J[7])+clip(d, halo(x+sg*22, y+8, (R_*1.0, R_*.72, R_*.42), (J[5], J[4], J[3]), i, .92))
        P_, _ = piqueur(sg, i % 3 != 1); e = 1.32; yb = y+R_*.62; P_ = place(P_, x-sg*14, yb, e)
        k = [(x-sg*14+sg*e*u, yb+e*v) for u, v in (((3, -72), (-24, -84)) if i % 3 != 1 else ((22, -36), (44, -30)))]; pic = trait([((k[0][0]*1.5-k[1][0]*.5), (k[0][1]*1.5-k[1][1]*.5)), k[1]], 5, 4, NUIT)
        dx, dy = k[1][0]-k[0][0], k[1][1]-k[0][1]; L = math.hypot(dx, dy); nx, ny = -dy/L, dx/L; pic += trait(courbe([(k[1][0]+nx*24-dx*.22, k[1][1]+ny*24-dy*.22), k[1], (k[1][0]-nx*24-dx*.22, k[1][1]-ny*24-dy*.22)], 5), 5, 5, NUIT)
        s += clip(d, p(f'M{x-120} {yb-2:.0f}H{x+120}V{yb+60:.0f}H{x-120}Z', NUIT)+pic+G_(P_, NUIT)+lisere(P_, sg*2, -1.4, J[1])+lampe(x+sg*46, yb-27, .34, False))
        s += lisere(G, 0, 3, J[4])
        for j, a in enumerate((16, 30)): s += ''.join(trait([(x+(R_*1.12+a)*math.cos(t), y+(R_*.82+a)*math.sin(t)) for t in [c+(.30)*(u/8-.5) for u in range(9)]], 3.4-j, 3.4-j, J[4+j], .8) for c in (-math.pi/2-.7, -math.pi/2+.7))      # le bruit
    return s+nuit(540, 600, op=.16)
def p38():
    """Même cadre. Les quatorze trous sont devenus quatorze graines ; de chacune une tige monte vers le jour. Pour animer : les trous rétrécissent en graines, les tiges montent, percent l'herbe et s'ouvrent."""
    r = random.Random(380); b = 262; s = surface(r)+terre_(b, r); H = ''
    for i, (x, y) in enumerate(SOUS):
        X = 58+((sorted(q[0] for q in SOUS)).index(x))*74; X = max(40, min(1044, X+r.uniform(-10, 10))); h = r.uniform(64, 118); w = r.uniform(26, 54)*(1 if i % 2 else -1)
        A = courbe([(x, y-14), (x+w, y-(y-b)*.24), (mix(x, X, .5)-w, y-(y-b)*.55), (X+w*.3, b+70), (X, b+6)], 12); s += trait(A, 15, 7, '#0b1011')+trait(A, 9, 5, V[2])+trait([(u-1.6, v) for u, v in A], 2.6, 1.6, V[0]); H += pousse(X, b+10, h, r, V[2], V[0], 2)
        for j in (14, 24, 33):
            if j < len(A)-6: u, v = A[j]; q = r.choice((-1, 1)); l = r.uniform(13, 22); s += S([(u, v, 1), (u+q*l*.4, v-l*.6), (u+q*l*1.1, v-l*.7, 1), (u+q*l*.7, v-l*.05)], V[1], n=4)
        s += g('', halo(x, y, (64, 44), (V[5], V[3]), i), .55)
        for q in range(6): a = math.pi*(.12+.76*q/5); L = r.uniform(34, 78); s += trait(courbe([(x+9*math.cos(a), y+12*math.sin(a)), (x+L*.5*math.cos(a)+r.uniform(-8, 8), y+L*.55*math.sin(a)+8), (x+L*math.cos(a)+r.uniform(-10, 10), y+L*math.sin(a)+10)], 6), 4.4, 1, V[1])
        s += g(f'translate({x} {y}) rotate({r.uniform(-28, 28):.0f})', S([(0, -26, 1), (15, -12), (17, 6), (8, 20), (-6, 21), (-16, 8), (-14, -10)], NUIT)+S([(0, -22, 1), (11, -10), (12, 5), (4, 16), (-6, 15), (-12, 5), (-10, -9)], J[2])+S([(-1, -18, 1), (4, -8), (1, 6), (-7, 8), (-8, -5)], J[0]))
    return s+H+nuit(540, 600, op=.16)


# ------------------------------------------------------------ 39 · l'armée noire
def p39():
    """Un champ labouré, le soleil au ras de la terre. Entre les pousses, des hommes noirs sortent des sillons : ici une tête, là des épaules. Pour animer : ils montent, chacun à son heure ; il suffit de les faire glisser derrière leur motte."""
    vert(); r = random.Random(390); hz = 560; vy = hz-26; s = M.ciel(r=0, bas=hz)+M.disque(540, hz-30, 200)+pays2(hz+2, 39, vide=(300, 780)).replace(J[4], V[2])+p(f'M-20 {hz}H1100V1400H-20Z', TERRE[1]); q = lambda u, y: 540+u*(y-vy)
    Y = [hz+i*i*.53 for i in range(41)]; us = [(-9.6+i*.40) for i in range(49)]
    for i, (a, c_) in enumerate(zip(us, us[1:])):
        k = abs(a+.2); s += p(poly([(q(a, y), y) for y in Y]+[(q(a+.17, y)+math.sin(y/40+i)*1.5, y) for y in Y[::-1]]), TERRE[2])+p(poly([(q(a+.17, y), y) for y in Y]+[(q(a+.235, y), y) for y in Y[::-1]]), V[4] if k > 1.2 else V[3])
    for _ in range(520): y = hz+6+r.random()**1.3*800; u = r.choice(us)+r.uniform(-.05, .3); x = q(u, y); k = (y-vy)/800; s += S(galet(x, y, 26*k+1, 11*k+1, r, .24, 7), TERRE[r.choice((0, 1, 2, 3))], n=3) if -40 < x < 1120 else ''
    P_ = []; y = hz+16
    while y < 1470:
        k = (y-vy)/860
        for u in us:
            x = q(u+.2+r.uniform(-.02, .02), y+r.uniform(-8, 8)*k)
            if -60 < x < 1140: P_.append((y+r.uniform(-14, 14)*k, x, k, r.random() < (.62 if k < .30 else .44)))
        y += 6+92*k
    for y, x, k, h in sorted(P_):
        if h and k > .04:
            t = 330*k; e = t/190; em = r.choice((.18, .30, .42, .55, .70)); T_, C_ = ouvrier(r.choice(GENRES[:8]), r); yy = y+20*e-190*e*em; C_, T_ = place(C_, x, yy, e), place(T_, x, yy, e); m = box(-300, -300, 1400, y); C_, T_ = C_.intersection(m), T_.intersection(m); dx = max(-1, min(1, (540-x)/220))*(1+3*k)
            s += p(poly([(x-15*e, y), (x+15*e, y), (x+15*e+(x-540)*.30*em, y+110*e*em), (x-15*e+(x-540)*.30*em, y+110*e*em)]), NUIT, op=.5)+G_(C_, NUIT)+lisere(C_, dx, -1-1.6*k, V[2])+G_(T_, NUIT)+lisere(T_, dx, -1-1.8*k, V[1])
            s += S([(x-34*e, y+9*e, 1), (x-24*e, y-7*e), (x-8*e, y-3*e), (x+6*e, y-9*e), (x+22*e, y-5*e), (x+36*e, y+9*e, 1), (x, y+15*e)], TERRE[3])+trait(courbe([(x-24*e, y-6*e), (x-8*e, y-2*e), (x+6*e, y-8*e), (x+22*e, y-4*e)], 3), 3*k+.8, 1, V[3])
        elif k > .03: s += pousse(x, y, 74*k+4, r, V[2] if k < .6 else V[3], V[1], 2)
    return s+nuit(540, 720)


# ------------------------------------------------------------ 40 · les sillons, vus du ciel
def p40():
    """Vu de très haut. Des sillons à perte de vue, et dans chacun, des hommes debout, minuscules, avec leurs ombres. Étienne passe sur la route, les cheveux blancs. Pour animer : ils apparaissent l'un après l'autre le long des sillons, comme une ligne qu'on écrit."""
    r = random.Random(400); s = fond(V[5]); f = lambda i, x: -330+i*78+150*math.sin(x/420+.5)+26*math.sin(x/170+i*.05)+x*.16; X = list(range(-30, 1131, 15))
    for i in range(24):
        s += p(poly([(x, f(i, x)) for x in X]+[(x, f(i, x)+62) for x in X[::-1]]), teinte(V[4], V[5], .5 if i % 2 else 0))+trait([(x, f(i, x)+3) for x in X], 6, 6, V[3])+p(poly([(x, f(i, x)+60) for x in X]+[(x, f(i, x)+76+3*math.sin(x/19+i)) for x in X[::-1]]), TERRE[2])
        for _ in range(30): x = r.uniform(-20, 1100); y = f(i, x)+r.uniform(8, 52); a = r.uniform(5, 11); s += S([(x, y, 1), (x+a*.5, y-a*.5), (x+a*1.3, y-a*.2, 1), (x+a*.6, y+a*.35)], V[r.choice((2, 3, 3))], .8, n=3)
        for _ in range(16): x = r.uniform(-20, 1100); y = f(i, x)+r.uniform(60, 76); s += S(galet(x, y, r.uniform(8, 20), r.uniform(3, 7), r, .2, 7), TERRE[r.choice((0, 1, 3))], n=3)
    A = courbe([(-40, 1250), (200, 1130), (420, 1170), (640, 1010), (860, 1000), (1130, 830)], 12); s += trait(A, 50, 36, TERRE[3])+trait(A, 40, 28, V[1], .55)      # la route
    ligne = LineString(A)
    H_ = []
    for i in range(24):
        x = r.uniform(-20, 40)
        while x < 1100:
            y = f(i, x)+26+r.uniform(-5, 5)
            if -20 < y < 1420 and ligne.distance(Point(x, y)) > 40 and r.random() < .9: H_.append((y, x))
            x += r.uniform(42, 66)
    H_.append((1018, 640))
    for y, x in sorted(H_):
        lui = (y, x) == (1018, 640); t = (40+y*.022)*(1.12 if lui else r.uniform(.9, 1.1)); e = t/190; T_, C_ = ouvrier(r.choice(GENRES[:10]), r); P_ = place(unary_union([T_, C_]), x, y-164*e, e)
        s += p(poly([(x-6*e*3, y), (x+6*e*3, y), (x-t*1.05+5, y+t*.62), (x-t*1.15, y+t*.60)]), NUIT, op=.5)+G_(P_, NUIT)+lisere(P_, 1.4, -1.3, V[1])+(el(round(x), round(y-162*e), 4.4, 5, '#ffffff') if lui else '')
    return s+nuit(540, 640)


# ------------------------------------------------------------ 41 · les quatorze pioches ont des feuilles
def p41():
    """Le cadre du plan 3, au printemps : les quatorze manches ont repris vie. Pour animer : les feuilles s'ouvrent une à une ; pour la boucle, le vert redevient neige et la route est vide, comme au plan 1."""
    vert(); s = lointain().replace(J[4], V[2]); c = champ()
    for a, b in ((N[3], V[3]), (N[4], V[4]), (N[5], V[5]), (J[8], TERRE[2])): c = c.replace(a, b)
    r = random.Random(41); L = []
    for _ in range(420):
        y = HZ+8+r.random()**1.25*600; x = r.uniform(-20, 1100)
        if abs(x-540) > .30*(y-F0)+8: L.append((y, x))
    c += ''.join(pousse(x, y, 5+(y-F0)*.062, r, V[4], V[r.choice((1, 2, 2))], 2) for y, x in sorted(L))
    def feuilles(x, y, e, a, r_):
        o = ''; R_ = random.Random(int(x*3+y)); q = lambda u, v: (x+e*(u*math.cos(math.radians(a))-v*math.sin(math.radians(a))), y+e*(u*math.sin(math.radians(a))+v*math.cos(math.radians(a))))
        for i in range(9):
            v = -34-i*10.5; sg = 1 if i % 2 else -1; b = q(sg*2, v); l = e*R_.uniform(17, 27); m = (b[0]+sg*l*.55, b[1]-l*.34); o += trait([b, m], 3*e+.6, 1.4*e+.4, V[4])
            for k, t in ((1., .1), (.8, -.7), (.7, .7)): u = m[0]+sg*l*k*math.cos(t)*.9; w = m[1]-l*k*(.35-math.sin(t)*.5); o += S([(m[0], m[1], 1), (m[0]+(u-m[0])*.4-(w-m[1])*.32, m[1]+(w-m[1])*.4+(u-m[0])*.32*sg*-.6), (u, w, 1), (m[0]+(u-m[0])*.5+(w-m[1])*.28, m[1]+(w-m[1])*.5+(u-m[0])*.28*sg*.6)], V[R_.choice((0, 1, 1, 2))], n=4)
        return o
    M_ = M.ton; M.ton = lambda *a, **k: None                                     # p3 remet le ton jaune : on garde le printemps
    try: o = p3(s+c, feuilles)
    finally: M.ton = M_
    return o


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or range(35, 42)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
