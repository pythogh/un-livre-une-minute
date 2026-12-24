"""Livre 10, plans 1 à 8 : la place, le carrosse, le bourreau, « on l'aime », Paris, l'étal, le cloître, le nez."""
from plat import *
from base import _al
from affiche import _f

DX, DY, DR = 540, 500, 300                                                   # le disque, le même du plan 1 au plan 5


# ------------------------------------------------------------ le bourreau, sa croix, son échafaud
def bras_a(q, a, b):
    """Les deux bras, en degrés depuis la verticale basse : a au bras, b à l'avant-bras (gauche, droite)."""
    for i, sg in enumerate((-1, 1)):
        r, k = math.radians(sg*a[i]), math.radians(sg*b[i]); E = (sg*15, -103); C_ = (E[0]+24*S(r), E[1]+24*C(r)); M = (C_[0]+21*S(k), C_[1]+21*C(k))
        q['bras'][i].update(epaule=E, coude=C_, poignet=M, main=(M[0]+7*S(k), M[1]+7*C(k)), angles=(r, k))
def tricorne(x, y, k, c, lum, r=0): return mets(x, y, k, p('M-24 0Q-15 -9 -10 -10Q-8 -23 0 -23Q8 -23 10 -10Q15 -9 24 0Q12 7 0 6Q-12 7 -24 0Z', c)+p('M-24 0Q-12 7 0 6Q12 7 24 0Q12 3.4 0 3Q-12 3.4 -24 0Z', lum), r)
def bourreau(x, y, h, a, b, t, chapeau=True, barre=None):
    """De face, noir, large d'épaules. barre : None, 'main', ou une hauteur."""
    e = h/138; Q = {}
    def cost(q):
        bras_a(q, a, b); Q['m'] = [u['main'] for u in q['bras']]
        s = MA.manches(q, NN)+p(forme([(-6, -114), (-17, -110), (-22, -100), (-18, -80), (-19, -60), (-21, -36, 1), (21, -36, 1), (19, -60), (18, -80), (22, -100), (17, -110), (6, -114)]), NN)
        s += p(forme([(-12, -96, 1), (12, -96, 1), (15, -34, 1), (-15, -34, 1)]), BOR)+R(-19, -71, 38, 5, BRI)+R(-4, -72, 8, 7, PEAU)      # le tablier de cuir
        s += p(forme([(-6, -110), (-7, -118), (-9, -124), (-8, -132), (0, -136), (8, -132), (9, -124), (7, -118), (6, -110)]), NN)
        return s+(tricorne(0, -130, .86, NN, BRI) if chapeau else '')
    s = MA.figure(MA.JOINT, cost, NN, 1.25, pose=1, face=1); m = Q['m']
    if not chapeau: s += tricorne(m[1][0], m[1][1]-3, .86, NN, BRI, 14*S(t*7))
    if barre == 'main': s += p(poly([(m[0][0]-26, m[0][1]-2.4), (m[1][0]+26, m[1][1]-2.4), (m[1][0]+26, m[1][1]+2.4), (m[0][0]-26, m[0][1]+2.4)]), NN)+R(m[0][0]-26, m[0][1]-2.4, 52+m[1][0]-m[0][0], 1.4, BRI)
    return g(f'translate({x:.1f} {y:.1f}) scale({e:.4f})', s)
def echafaud(y=905):
    s = ''.join(R(DX+sg*x-13, y+30, 26, 420, NUI) for sg in (-1, 1) for x in (110, 290))+pg((DX-290, y+60), (DX-278, y+44), (DX-120, y+330), (DX-136, y+338), c=NUI)+pg((DX+290, y+60), (DX+278, y+44), (DX+120, y+330), (DX+136, y+338), c=NUI)
    return s+R(DX-340, y, 680, 34, NUI)+R(DX-340, y, 680, 6, PEAU)+''.join(R(DX-300+i*75, y+6, 3, 28, BOR) for i in range(9))
def croix(y=905): return ''.join(pg((DX-sg*182, y-430), (DX-sg*150, y-448), (DX+sg*182, y-16), (DX+sg*150, y+2), c=BOR) for sg in (-1, 1))+el(DX, y-224, 15, 15, NUI)
VILLE = [(70, 210, 250, 1), (262, 170, 180, 2), (-120, 220, 330, 3)]
def ville(y, c, toit, fen, lum=()):
    """Grasse, de face, identique des deux côtés de l'axe."""
    return sym(''.join(maison(x, y, w, h, c, toit, fen, i) for x, w, h, i in VILLE))
def place(t):
    """La même place pour les plans 1 à 4 : seul le recul change."""
    k = douce(-.4, 2.45, t); r = rampe(6.15, 7.0, t); z = zoom(.46, 1, k)*zoom(1, .80, r); zv = zoom(.60, 1.04, k)*zoom(1, .90, r); zd = zoom(.78, 1, k)
    dy = 70*(1-rampe(4.4, 5.3, t))*rampe(1.8, 2.6, t); s = ciel(BRI, '#c05a47', t)+disque(DX, DY, DR*zd)
    s += pres(zv, dep(0, dy*.4, ville(905, '#7a2326', BOR, '#96362f')+R(-700, 900, 2500, 900, '#4a1016')), DX, 760)
    hau = 1-rampe(5.05, 5.5, t); a = mix(17, 152, hau); b = mix(9, 172, hau); ch = t < 6.55; q = rampe(6.45, 6.95, t)
    lache = t > 5.55; yb = min(1, max(0, (t-5.55)/.28))**2; saut = amorti(t-5.83, 14, 9, 22)
    A_, B_ = (a, mix(a, 158+7*S(t*7), q)), (b, mix(b, 174+10*S(t*7+.5), q))
    barre = 'main' if not lache else None; E = croix()+echafaud()+bourreau(DX, 905, 420, A_, B_, t, chapeau=q < .35, barre=barre)
    if lache: e = 420/138; y0 = 745.5; yy = mix(y0, 897, yb)-abs(saut); E += g(f'rotate({3.2*S(PI*min(1, yb))*(1 if t < 5.83 else 0):.2f} 540 {yy:.1f})', R(DX-159.5, yy-7.3, 319, 14.6, NN)+R(DX-159.5, yy-7.3, 319, 4.3, BRI))
    s += pres(z, dep(0, dy, E), DX, 760)
    s += pres(zoom(.62, 1, k)*zoom(1, .92, r), dep(0, dy*1.4, foule([(1120, .72, .75), (1190, .92, .45), (1290, 1.2, .1)], t, NUI, BOR, PEAU)), DX, 760)
    if t < 2.2:                                                                # au premier plan, les toits d'où l'on regarde : on passe au-dessus
        zf = zoom(1, 3.4, k); o = pg((-900, 1010), (-60, 850), (330, 1120), (480, 1235), (480, 2400), (-900, 2400), c=NN)+pg((-900, 1010), (-60, 850), (480, 1235), (480, 1249), (-60, 866), (-900, 1026), c=PEAU)
        o += R(92, 800, 64, 190, NN)+R(84, 790, 80, 16, NN)+R(150, 806, 6, 170, BRI)+''.join(tr(f'M{-60+i*62} {884+i*44}L{-150+i*50} 1500', BOR, 5) for i in range(9)); s += pres(zf, sym(o), DX, 640)
    return s
def parfum_place(t, av):
    """Il part de derrière lui, monte, passe derrière le bourreau et finit en couronne autour du soleil."""
    if t < 3.6 or t > 9: return ''
    d = car_y(t); a = _f(3.6, 6.7, t); a = a*(1.6-.6*a); L = [(540, 640+d), (650, 530+d), (820, 430+d*.9), (900, 250+d*.15), (720, 88), (420, 84), (200, 230), (160, 480), (215, 720), (80, 880), (-140, 940)]
    i = douce(4.3, 5.6, t); return fum(pousse(spline(L, 170), 0, max(.02, a)), mix(40, 58, i), t, n=20, gr=1, tours=2.0, bouts=(.0, .1), a=8)


# ------------------------------------------------------------ 2 : le carrosse, de côté, énorme. La portière s'ouvre : il est là
def car_y(t): return 1500*douce(4.25, 5.15, t)
def roue(x, y, r, a): return el(x, y, r, r, 'none', NUI, 26)+el(x, y, r-22, r-22, 'none', BOR, 5)+''.join(tr(f'M{x} {y}L{x+(r-10)*C(a+i*PI/6):.1f} {y+(r-10)*S(a+i*PI/6):.1f}', NUI, 13) for i in range(12))+el(x, y, 34, 34, NUI)+el(x, y, 15, 15, BRI)
def carrosse(t):
    ar = 1-sort(1.75, 2.85, t); X = 1500*ar; d = car_y(t)
    if d > 1480 or t < 1.6: return ''
    rou = X/210; s = dep(0, 170*(1-rampe(1.6, 2.2, t)), R(-3000, 1262, 6200, 900, NUI)+R(-3000, 1262, 6200, 7, BRI))
    s += sym(roue(118, 1092, 176, rou) if ar < .001 else '') if ar < .001 else roue(118, 1092, 176, -rou)+roue(962, 1092, 176, -rou)
    s += p('M60 330Q540 236 1020 330L1000 372H80Z', NUI)+p('M60 330Q540 236 1020 330L1018 337Q540 246 62 337Z', PEAU)+el(540, 262, 26, 20, NUI)+el(540, 236, 13, 13, NUI)
    s += p('M92 366H988Q1010 640 948 860Q900 1052 760 1090H320Q180 1052 132 860Q70 640 92 366Z', NN)+p('M118 700H962L948 772H132Z', BOR)      # la caisse
    s += sym(p('M150 424H330V654H138Q136 520 150 424Z', BOR)+p('M166 440H314V638H154Q152 530 166 440Z', '#7a2326')+p('M314 440V638H240Q300 560 314 440Z', BOR)+R(26, 470, 40, 74, NUI)+R(33, 480, 26, 54, CREME)+p('M22 470L46 446L70 470Z', NUI)+R(42, 544, 8, 60, NUI))
    po = 'M392 1052V470Q392 398 540 394Q688 398 688 470V1052Z'; o = rampe(2.95, 3.85, t)
    s += p('M378 1064V466Q378 382 540 378Q702 382 702 466V1064Z', BRI)
    B_ = mix(1, 0, o)
    s += clip(po, R(380, 380, 320, 700, CREME)+el(540, 640, 250, 250, IVO)+(fum(pousse(spline([(540, 640), (640, 520), (800, 420), (860, 220)], 80), 0, .9), 20, t, op=0) if 0 else ''))
    lui = dos(540, 1052, 470, NN, None, t)
    vu = R(392+296*C(o*PI/2*.97), 380, 700, 700, NN).split('d="')[1].split('"')[0]; lui = clip(vu, lui); s += clip(po, lui)
    if True:                                                                   # le battant tourne sur ses gonds, à gauche ; il s'amincit, montre son chant
        w = 296*C(o*PI/2*.97); ch = 16*S(o*PI/2); f = max(.02, w/296); F = p('M392 1052V470Q392 398 540 394Q688 398 688 470V1052Z', NN)+p('M424 640V486Q424 430 540 428Q656 430 656 486V640Z', '#7a2326')+p('M424 640V486Q424 430 540 428L656 470V486Z', BRI)+R(392, 700, 296, 72, BOR)+R(640, 730, 26, 12, PEAU)
        s += g(f'translate(392 0) scale({f:.4f} 1) translate(-392 0)', F)+R(392+w, 440+30*0, ch, 612, BRI)
    s += R(420, 1064, 240, 22, NUI)+R(440, 1130, 200, 16, NUI)+R(440, 1130, 200, 5, PEAU)+R(452, 1086, 8, 50, NUI)+R(620, 1086, 8, 50, NUI)
    return s, lui
def scene_place(t):
    s = place(t); X = 1500*(1-sort(1.75, 2.85, t)); d = car_y(t)
    c = carrosse(t)
    if c:
        z = 1+.035*_f(2.7, 4.6, t); s += dep(X, d, pres(z, c[0], 540, 760))
        if t > 3.6: s += parfum_place(t, 1)+dep(X, d, pres(z, c[1], 540, 760))
    elif t > 3.6: s += parfum_place(t, 1)
    if t > 6.2: s += liesse(t)
    return s


# ------------------------------------------------------------ 4 : des bras levés, des chapeaux en l'air
def bras_leve(x, y, k, r, main, c, lum):
    """Un bras tendu vers le ciel : manche, poignet blanc, main ouverte ou chapeau."""
    s = p('M-34 900L-27 150Q-24 60 -19 20H19Q24 60 27 150L34 900Z', c)+p('M-21 34H21L23 6Q0 -4 -23 6Z', lum)
    if main == 0: s += p('M-14 8Q-24 -20 -34 -32Q-36 -42 -26 -40Q-18 -34 -13 -26Q-20 -60 -22 -78Q-16 -88 -11 -78L-6 -44Q-6 -74 -4 -92Q2 -100 6 -92L5 -45Q10 -70 14 -84Q22 -88 22 -78L14 -36Q22 -52 28 -58Q36 -58 33 -48Q24 -20 14 8Z', c)
    else: s += p('M-14 8Q-20 -20 -12 -36H12Q20 -20 14 8Z', c)+tricorne(0, -34, 2.9, c, lum)
    return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({k:.3f})', s)
CHAP = [(-330, 7.0, 1560, 3.1, -1), (330, 7.05, 1600, 3.1, 1), (-190, 6.75, 1720, 2.6, 1), (195, 6.8, 1700, 2.7, -1), (-430, 7.25, 1450, 3.5, 1), (425, 7.3, 1420, 3.4, -1), (-70, 7.15, 1820, 2.3, -1), (85, 7.25, 1840, 2.4, 1)]
def liesse(t):
    s = ''
    for x, t0, v, k, sg in CHAP:
        u = t-t0
        if u > 0: y = 1330-v*u+1080*u*u; s += tricorne(540+x*(1+.10*u), y, k, NN, PEAU, sg*(8+20*S(1.9*u)))
    B = [(-60, 1010, .92, 9, 0), (90, 900, 1.0, 7, 1), (238, 1030, .84, 5, 0), (366, 1130, .74, 2, 1)]
    for j, (x, y, k, r, m) in enumerate(B):
        for sg in (-1, 1):
            q = 1-sort(6.25+.09*j+(.05 if sg > 0 else 0), 6.95+.09*j, t); yy = y+560*q+13*S(t*6.4+j*2+sg); s += g(f'translate({540 if sg < 0 else 540} 0) scale({-sg} 1) translate(-540 0)', bras_leve(x, yy, k*1.15, r+5*S(t*5.3+j+sg), m if sg < 0 else 1-m, NN, PEAU))
    return s


# ------------------------------------------------------------ 5 : Paris. Une seule grande affiche verticale, qu'on descend
YB = 1670                                                                     # le chemin de la caméra
def poisson(x, y, l, r=0, c=PEAU, c2=RV, s_=1): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({l/200*s_:.3f} {l/200:.3f})', p('M-100 0Q-60 -34 -10 -32Q50 -28 78 -4L106 -26Q100 0 106 26L78 4Q50 28 -10 30Q-60 32 -100 0Z', c)+p('M-96 4Q-60 32 -10 30Q50 28 78 4Q30 12 -20 10Q-60 10 -96 4Z', c2)+el(-74, -6, 5, 5, NN)+p('M-52 -22Q-42 0 -52 20L-47 20Q-36 0 -46 -23Z', c2))
def bebe(k=1., t=0, dim=0.):
    """Emmailloté, couché sur le côté : un cocon de linge, un béguin, un œil fermé. (0, 0) : le sol, au milieu."""
    q = lambda c: eteins(c, dim); b = 1.6*S(t*2.1); B = forme([(-168, -30), (-158, -62-b*.5), (-110, -88-b), (-30, -100-b), (44, -92-b), (92, -70), (100, -30), (84, -8), (30, 0), (-90, 0), (-150, -8)])
    s = p(B, q(IVO))+clip(B, p(forme([(-180, 10, 1), (-160, -26), (-60, -22), (60, -26), (110, -40, 1), (110, 10, 1)]), q(PEAU))+''.join(p(forme([(x, 8, 1), (x+34, -50), (x+48, -112, 1), (x+61, -112, 1), (x+49, -48), (x+17, 8, 1)]), q(RV)) for x in (-150, -92, -34, 24)))
    s += el(118, -52-b*.3, 47, 46, q(CREME))+p(f'M84 {-86-b*.3:.1f}Q92 -104 122 -102Q164 -98 168 -56Q166 -14 126 -4Q106 -2 96 -14Q128 -22 128 -50Q126 -76 84 -86Z', q(IVO))+p('M150 -88Q166 -76 168 -54Q166 -14 126 -4Q152 -22 152 -52Q152 -72 142 -92Z', q(PEAU))
    return g(f'scale({k:.3f})', s+p('M94 -50Q103 -43 113 -49L113 -45Q103 -38 93 -46Z', q(BOR))+el(108, -28, 8, 5, q(PEAU)))
def paille(y, c, n=26, gr=3): return ''.join(tr(f'M{540+430*_al(gr, i):.0f} {y+14*_al(gr+1, i):.0f}l{46*_al(gr+2, i):.0f} {-10-12*abs(_al(gr+3, i)):.0f}', c, 5) for i in range(n))
def marchande(x, y, sg, c, bon): return g(f'translate({x} {y}) scale({sg} 1)', p(forme([(-92, 260, 1), (-86, 60), (-58, 6), (-18, -12), (18, -12), (58, 6), (86, 60), (92, 260, 1)]), c)+p(forme([(-40, 0), (0, 44), (40, 0), (16, -14), (-16, -14)]), bon)+p(forme([(-22, -8), (-25, -44), (0, -62), (25, -44), (22, -8), (0, 2)]), c)+p(forme([(-36, -34), (-34, -74), (0, -98), (34, -74), (36, -34), (0, -50)]), bon))
def etal_dos(t, L=1.):
    """Ce qu'on voit entre les pieds de table : le marché, des jupes et des bas, à contre-jour."""
    s = R(0, 1990, 1080, 720, BRI)+R(0, 1990, 1080, 40, BOR); m = 6*S(t*1.6)
    for x, w, k in ((236, 150, 0), (844, 150, 1)):
        d = m*(1 if k % 2 else -1)
        if k < 2: s += p(forme([(x-w*.5+d, 1960, 1), (x-w*.62+d, 2200), (x-w*.8, 2318, 1), (x+w*.8, 2318, 1), (x+w*.62+d, 2200), (x+w*.5+d, 1960, 1)]), ENC)+''.join(R(x+q-11, 2318, 22, 110, CREME)+p(f'M{x+q-13} 2446V2418H{x+q+13}L{x+q+26} 2446Z', NUI) for q in (-34, 30))
        else: s += ''.join(p(forme([(x+sg*22-15+d, 1960, 1), (x+sg*22-13+d*.5, 2240), (x+sg*22-10, 2400), (x+sg*22-22, 2446, 1), (x+sg*22+16, 2446, 1), (x+sg*22+11, 2400), (x+sg*22+14+d*.5, 2240), (x+sg*22+15+d, 1960, 1)]), BOR) for sg in (-1, 1))
    return s
def dessous(t, L=1., table=1.):
    """Sous l'étal : le noir, deux pieds de table, le sol. L : la lumière du marché."""
    s = clip('M150 1980H930V2446H150Z', etal_dos(t))+(p('M150 1980H930V2446H150Z', NN, op=1-L) if L < 1 else '')
    c = lambda u: teinte(NN, u, table); s += R(-20, 2446, 1120, 900, c(teinte(ENC, BOR, L)))+R(150, 2446, 780, 7, c(BRI if L > .5 else teinte(ENC, BRI, 2*L)))
    for x, w in ((-20, 170), (930, 170)): s += R(x, 1980, w, 1400, NN)
    return s+R(143, 1990, 8, 456, c(teinte(NN, BRI, L)))+R(929, 1990, 8, 456, c(teinte(NN, BRI, L)))
def paris(t):
    y = YB*douce(9.35, 12.45, t); m = 1500*(1-sort(7.75, 8.95, t)); j = rampe(7.75, 8.6, t); s = ciel(teinte(BRI, PEAU, j), teinte('#c05a47', CREME, j), t)
    s += dep(0, -y*.80, disque(DX, DY, DR)); C1, C2, C3 = '#b5564a', '#8a3230', BOR
    if y < 1500:
        s += dep(0, m-y*.86, R(-10, 1005, 1100, 900, '#9c423b')+notre_dame(540, 1010, 2.05, C2, BOR, ENC))+dep(0, m*1.25-y*.93, sym(maison(-14, 1120, 236, 640, C1, C2, C3, 1)+maison(206, 1120, 200, 470, '#9c423b', BOR, ENC, 2))+R(-10, 1100, 1100, 700, '#9c423b'))
        s += dep(0, m*1.6-y, sym(maison(60, 1660, 250, 640, BOR, ENC, NUI, 4, ((1, 2),), ca=PEAU)+maison(290, 1660, 206, 520, ENC, NUI, BOR, 5, ((0, 1),), ca=PEAU))+maison(540, 1660, 290, 430, BOR, NUI, ENC, 6, ((1, 0),), ca=PEAU))
    s += dep(0, m*1.6-y, dessous(t)+etal(t)+enfant6(t))
    return s
def etal(t):
    s = R(-10, 1500, 1100, 420, ENC)+marchande(300, 1700, 1, BOR, CREME)+marchande(780, 1700, -1, BOR, CREME)
    s += ''.join(R(x-2, 1520, 4, 60, PEAU)+poisson(x, 1650, 150, -90, CREME if i % 2 else PEAU, RV) for i, x in enumerate((90, 190, 480, 600, 890, 990)))      # les poissons pendus
    s += ''.join(poisson(x, 1884+8*(i % 2), 236, 0, (CREME, PEAU, IVO)[i % 3], RV, 1 if x < 540 else -1) for i, x in enumerate((110, 325, 755, 970)))+''.join(poisson(x, 1840, 220, 0, (PEAU, IVO)[i % 2], RV, 1 if x < 540 else -1) for i, x in enumerate((215, 865)))+p('M400 1908L424 1822H656L680 1908Z', RM)+''.join(el(450+i*36, 1822, 25, 18, (IVO, PEAU)[i % 2]) for i in range(6))
    s += R(-10, 1904, 1100, 86, NUI)+R(-10, 1904, 1100, 8, PEAU)+''.join(R(i*154, 1912, 3, 78, BOR) for i in range(8))
    n = 9; w = 1080/n; v = 5*S(t*2)                                          # la bâche rayée, de face
    for i in range(-1, n+1): x = i*w; c = CA if i % 2 else CREME; s += p(f'M{x:.1f} 1352H{x+w+.6:.1f}V{1540+v:.1f}A{w/2:.1f} 40 0 0 1 {x:.1f} {1540+v:.1f}Z', c)
    return s+R(-10, 1340, 1100, 18, NUI)+R(-10, 1520+v, 1100, 5, NUI, op=.35)
XE, YE, KE = 540, 2520, 1.5                                                   # l'enfant : à l'écran, (540, 850), et il n'en bouge plus jusqu'à la fin du plan 7
def aretes(L): c = teinte(NN, PEAU, L); return ''.join(g(f'translate({540+sg*360} 2528) rotate({sg*8}) scale({sg*1.0} 1)', tr('M-52 0H52', c, 6)+''.join(tr(f'M{-36+i*17} {-15+i*1.6}L{-28+i*17} 0L{-36+i*17} {15-i*1.6}', c, 5) for i in range(5))+p('M52 -16L84 0L52 16Z', c)+el(62, -3, 3, 3, NN)+p('M-52 0L-76 -17V17Z', c)) for sg in (-1, 1))
def enfant6(t):
    return el(540, 2524, 330, 24, NUI)+paille(2518, RM)+aretes(1)+g(f'translate({XE} {YE})', bebe(KE, t))
def odeurs6(t):
    """Les odeurs du marché passent au-dessus de lui et l'évitent."""
    s = ''; f = 1-rampe(14.35, 14.8, t)
    for i, (y, h, c, t0) in enumerate(((600, 90, (CREME, PEAU, IVO, RV), 12.2), (500, 70, (PEAU, RV, CREME), 12.5), (690, 60, (IVO, CREME, PEAU), 12.8))):
        P = spline([(-160, y+40), (160, y-20), (330, y+70 if i == 2 else y), (540, y-h-60), (750, y+(70 if i == 2 else 0)), (930, y-30), (1260, y+40)], 110); s += fum(pousse(P if i % 2 else P[::-1], 0, rampe(t0, t0+1.4, t)), 44, t, c, n=13, op=.9*f, gr=i+2, tours=1.4)
    return s


# ------------------------------------------------------------ 7 : le cloître. Il ne bouge pas ; le monde change derrière lui
AR = 'M300 780V400Q300 160 540 160Q780 160 780 400V780Z'
def panier(k, L):
    """L'osier monte autour du linge."""
    if k < .01: return ''
    h = 104*k; c = lambda u: teinte(NN, u, L); F = f'M{540-320} {884-h:.1f}H{540+320}L{540+262} 900Q540 916 {540-262} 900Z'; s = p(F, c('#7a3b30'))
    s += clip(F, ''.join(R(210+i*46+(23 if j % 2 else 0), 884-104+j*27, 23, 25, c(BOR)) for i in range(16) for j in range(5)))+R(540-332, 884-h-9*min(1, 6*k), 664, 20*min(1, 6*k), c(RD)); return s
def cloitre(t):
    L = rampe(14.85, 15.45, t); fe = douce(16.05, 17.95, t); re = douce(18.0, 18.75, t); ou = 1-fe if t < 17.98 else re; s = R(-1200, -1200, 3500, 3600, NN)
    for j in range(9):                                                         # la pierre, à peine plus claire que le noir
        for i in range(-1, 8): s += R(i*170+(85 if j % 2 else 0)-60, j*90-30, 164, 84, teinte(NN, '#1f090d', L))
    s += R(-1200, 780, 3500, 1200, teinte(NN, '#1c080c', L))
    for d, c in ((74, ENC), (46, BOR), (20, ENC)): s += p(f'M{300-d} 780V400Q{300-d} {160-d} 540 {160-d}Q{780+d} {160-d} {780+d} 400V780Z', teinte(NN, c, L))
    if t < 18:
        b = ciel(CREME, IVO, t, L=((420, 330, 200, 16), (690, 260, 180, 14)))+el(540, 430, 130, 130, IVO)+sym(R(200, 520, 170, 300, RV)+p('M190 520L285 450L380 520Z', RD)+R(255, 580, 34, 60, RD))+p('M250 700H830V790H250Z', PEAU)+pg((490, 700), (590, 700), (700, 790), (380, 790), c=IVO)
        h = mix(330, 236, _f(14.9, 18, t)); y = mix(776, 742, _f(14.9, 18, t)); b += MA.s_eloigne(t, 540, y, taille=h, debut=15.1, cadence=1.35, costume=nourrice, c=NN)
        P = spline([(545, y-h*.72), (600, y-h*.86), (560, y-h*1.12), (650, y-h*1.32), (610, y-h*1.7), (720, y-h*1.95)], 80); b += fum(P, 26, t, (BRI, CV, RD, BRI), n=14, gr=4)
    pr = zoom(1, 4.4, rampe(18.2, 19.0, t))
    if t >= 18: b = pres(1/pr, nez_bg(t), 540, 560)
    s += clip(AR, b)+(clip(AR, noir(1-L)) if L < 1 else '')
    for sg in (-1, 1):                                                         # deux battants, lents
        w = 240*S((1-ou)*PI/2)
        if w > .8:
            F = clip('M300 780V400Q300 160 540 160V780Z', R(290, 150, 252, 640, teinte(NN, ENC, L))+''.join(R(300+i*60, 150, 4, 640, NN) for i in range(5))+R(300, 330, 240, 16, teinte(NN, BOR, L))+R(300, 640, 240, 16, teinte(NN, BOR, L))+el(512, 500, 11, 11, teinte(NN, RD, L)))
            f = g(f'translate(300 0) scale({w/240:.4f} 1) translate(-300 0)', F)+R(300+w-min(5, w/5), 180+220*(1-w/240)**2, min(5, w/5), 600-220*(1-w/240)**2, teinte(NN, RM, L*mix(.0, 1, min(1, ou*12)))); s += f if sg < 0 else g('translate(1080 0) scale(-1 1)', f)
    if t < 18: q = 240*ou; s += pg((540-q, 784), (540+q, 784), (540+q*2.1, 1400), (540-q*2.1, 1400), c=eteins(RD, 1-L*min(1, .35+ou)))+(pg((540-q*.5, 784), (540+q*.5, 784), (540+q*1.05, 1400), (540-q*1.05, 1400), c=eteins(PEAU, 1-L*min(1, .3+ou))) if q > 2 else '')
    if t >= 18: s = pres(pr, s, 540, 560)
    return s
def nourrice(q):
    a, d = q['pan']; c = NN
    return MA.manches(q, c)+p(poly(lissage([(-6, -112), (-14, -108), (-16, -94), (-11, -76), (-20, -60), (-29+a, -6, 1), (0, -3), (29+d, -6, 1), (20, -60), (11, -76), (16, -94), (14, -108), (6, -112)], 8)), c)+g(f"rotate({q['tete']*.4:.1f} 0 -112)", p(poly(lissage([(-6, -108), (-8, -116), (-12.5, -122), (-12, -133), (0, -140), (12, -133), (12.5, -122), (8, -116), (6, -108)], 8)), c)+p('M-13 -121Q0 -113 13 -121L16 -112Q0 -107 -16 -112Z', c))
def scene_cloitre(t):
    k = rampe(14.4, 14.85, t)
    if t < 14.85: s = dep(0, -YB, dessous(t, 1-k, 1-k)+etal(t)+R(-20, 1600, 1120, 390, NN, op=k)+g('', el(540, 2524, 330, 24, NUI)+paille(2518, teinte(RM, NN, k))+aretes(1-k)))+odeurs6(t)
    else: s = cloitre(t)
    if t < 18.0:
        d = .10*k+.86*rampe(16.8, 17.9, t); s += groupe(el(540, 902, 330, 20, NN, op=k)+dep(XE, YE-YB, bebe(KE, t, d))+groupe(panier(rampe(14.5, 15.0, t), (1-rampe(16.8, 17.9, t))*rampe(14.55, 15.2, t)), rampe(14.5, 14.75, t)), 1-rampe(17.55, 17.95, t))
    return s


# ------------------------------------------------------------ 8 : il sent tout. Son profil, énorme ; devant lui, ce qui sent
def pain(x, y): return p(forme([(x-86, y, 1), (x-92, y-34), (x-60, y-62), (x, y-70), (x+60, y-62), (x+92, y-34), (x+86, y, 1)]), BOR)+''.join(p(forme([(x+dx-13, y-20), (x+dx+6, y-60), (x+dx+18, y-58), (x+dx, y-18)]), CREME) for dx in (-42, 0, 42))
def rose_(x, y): return R(x-40, y-58, 80, 58, NUI)+R(x-46, y-64, 92, 10, NUI)+tr(f'M{x} {y-60}V{y-120}', NUI, 7)+p(f'M{x} {y-84}Q{x+40} {y-116} {x+48} {y-84}Q{x+22} {y-72} {x} {y-84}Z', NUI)+el(x, y-142, 41, 38, CV)+p(f'M{x-41} {y-142}A41 38 0 0 0 {x+41} {y-142}Q{x+20} {y-116} {x} {y-122}Q{x-24} {y-112} {x-41} {y-142}Z', CA)+p(f'M{x-30} {y-154}Q{x-4} {y-112} {x+31} {y-156}Q{x+24} {y-122} {x} {y-120}Q{x-22} {y-122} {x-30} {y-154}Z', CF)+p(f'M{x-16} {y-160}Q{x} {y-136} {x+17} {y-160}Q{x+10} {y-140} {x} {y-139}Q{x-10} {y-140} {x-16} {y-160}Z', CF)
def bouquin(x, y): return R(x-78, y-28, 156, 28, BOR)+R(x-70, y-22, 148, 16, CREME)+R(x-64, y-54, 136, 26, NUI)+R(x-64, y-48, 128, 14, PEAU)+R(x-16, y-122, 32, 68, CREME)+p(f'M{x-11} {y-126}Q{x-17} {y-150} {x} {y-172}Q{x+17} {y-150} {x+11} {y-126}Z', CV)
OBJ = [(300, rose_, ROUGE), (560, pain, (BRI, RD, BRI, BOR)), (820, lambda x, y: poisson(x, y-30, 196, 0, CREME, RV), (NUI, BOR, RM)), (1080, bouquin, (CA, BOR, RD))]
PROFIL = [(640, 330), (598, 372), (586, 430), (596, 476), (572, 524), (528, 578), (526, 600), (566, 616), (574, 632), (554, 650), (552, 664, 1), (578, 676), (558, 692), (562, 712), (580, 726), (570, 764), (592, 806), (650, 820), (712, 806), (740, 850), (742, 930), (690, 1000), (560, 1050), (470, 1140), (440, 1400, 1), (1400, 1400, 1), (1400, 1040), (1130, 980), (1010, 900), (984, 800), (1016, 700), (1040, 560), (1006, 400), (900, 280), (770, 250), (690, 276), (660, 306)]
def nez_bg(t):
    s = R(-1200, -1200, 3500, 3600, PEAU)+el(700, 560, 520, 520, CREME); a = rampe(18.3, 18.9, t)
    s += R(-60, -60, 440, 1500, BRI)+R(372, -60, 14, 1500, BOR)+R(0, 40, 340, 1400, BOR)
    for i, (y, f, c) in enumerate(OBJ): s += R(0, y-200, 340, 200, '#c86a58')+R(-20, y, 372, 22, NUI)+R(-20, y, 372, 5, PEAU)+f(172, y)
    b = 1.0+.012*S(t*2.4); s += g(f'translate(900 1000) scale({b:.4f}) translate(-900 -1000)', p(forme(PROFIL), BRI)+dep(9, 3, p(forme(PROFIL), NN)))
    for i, (y, f, c) in enumerate(OBJ):
        y0 = (y-186, y-74, y-60, y-176)[i]; P = spline([(180, y0), (300, y0-70), (380, mix(y0, 600, .45)+(40 if i < 2 else -40)), (450, mix(y0, 600, .8)+(34 if i % 2 else -34)), (536, 597)], 90); s += fum(pousse(P, 0, rampe(18.45+.22*i, 19.4+.22*i, t)), 30, t, c, n=15, gr=i+3, bouts=(.1, 0), ep=2.8)
    return s
def scene_nez(t):
    if t < 19.0: return cloitre(t)
    return pres(zoom(1, 1.06, _f(19.0, 20.3, t))*zoom(1, 5.4, rampe(19.75, 20.5, t)), nez_bg(t), 800, 580)+(R(0, 0, 1080, 1360, NN, op=rampe(20.38, 20.52, t)) if t > 20.38 else '')


def acte1(t):
    if t < 7.75: return scene_place(t)
    if t < 8.95:
        m = 1500*(1-sort(7.75, 8.95, t)); d = 1500*rampe(7.75, 8.75, t); s = paris(t); q = scene_place_sol(t); return s+dep(0, d, q)
    if t < 14.0: return paris(t)+(odeurs6(t) if t > 12.1 else '')
    if t < 18.0: return scene_cloitre(t)
    return scene_nez(t)
def scene_place_sol(t):
    """La place sans son ciel : elle descend et laisse le soleil."""
    z = .80; s = pres(.936, ville(905, '#7a2326', BOR, '#96362f')+R(-700, 900, 2500, 900, '#4a1016'), DX, 760)
    s += pres(z, croix()+echafaud()+R(DX-159.5, 889.7, 319, 14.6, NN)+R(DX-159.5, 889.7, 319, 4.3, BRI)+bourreau(DX, 905, 420, (17, 158+7*S(t*7)), (9, 174+10*S(t*7+.5)), t, chapeau=False), DX, 760)
    return s+pres(.92, foule([(1120, .72, .75), (1190, .92, .45), (1290, 1.2, .1)], t, NUI, BOR, PEAU), DX, 760)+parfum_place(t, 1)+liesse(t)
