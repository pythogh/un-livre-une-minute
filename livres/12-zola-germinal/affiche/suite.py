"""Germinal en jaune, plans 12 et 14 à 18 : la forêt, l'hiver, les soldats, les quatorze lampes. python3 livres/12-zola-germinal/affiche/suite.py [numéros] → out/germinal-jaune
   Échelle : sur un même sol, un homme mesure ECH*(y-horizon). Tout le monde passe par homme()."""
from debut import *


def homme(x, y, t, r, g_=None, noir=NUIT, lx=0, tl=3., lampe_=0, larg=1.):
    """Un mineur de taille t, les pieds en (x, y). lx : d'où vient la lumière (-1, 0, 1) ; lampe_ : 0 sans, 1 allumée, -1 éteinte."""
    g_ = g_ or r.choice(GENRES[:10]); T_, C_ = ouvrier(g_, r); e = t/185; C_, T_ = place(C_, x, y-164*e, e), place(T_, x, y-164*e, e); w = max(.6, 2.6*e)*larg
    s = G_(C_, noir)+lisere(C_, lx*w, -w*.7, lum(tl+.4))+G_(T_, J[9])+lisere(T_, lx*w, -w*.8, lum(tl))
    if lampe_ == 2: X, Y = x+(lx or 1)*20*e, y-226*e; B = place(bras_((0, 0), 158*(lx or 1), 176*(lx or 1), 44, 42, (8, 7, 5.4)), x+(lx or 1)*18*e, y-138*e, e); s += G_(B, noir)
    elif lampe_: X, Y = x+(lx or 1)*30*e, y-88*e
    if lampe_: s += (g('', el(X, Y+18*e, 42*e, 42*e, J[4])+el(X, Y+18*e, 26*e, 26*e, J[2]), .42)+lampe(X, Y, .46*e, False)) if lampe_ > 0 and e > .24 else (el(round(X, 1), round(Y, 1), max(1.6, 9*e), max(2, 12*e), J[1]) if lampe_ > 0 else '')
    return s
def soldat(x, y, t, fusil='epaule', c=NUIT, cl=None, sens=-1, w=1.):
    """Un soldat : képi, capote, fusil. Jamais de jaune sur lui : son liseré est gris."""
    cl = cl or N[3]; e = t/185
    B = [forme([(-10, -6), (-10.6, -20, 1), (-7, -23), (7, -23), (10.6, -20, 1), (10, -6)]), forme([(-9.6, -8), (-8.6, 4), (0, 9), (8.6, 4), (9.6, -8)]), membre([(0, 6, 5), (0, 16, 6)]), forme([(-6, 11), (-17, 15), (-22, 25), (-19, 52), (-18, 76), (-25, 122, 1), (25, 122, 1), (18, 76), (19, 52), (22, 25), (17, 15), (6, 11)]), forme([(-19, 15), (-25, 13), (-26, 19), (-18, 22)]), forme([(19, 15), (25, 13), (26, 19), (18, 22)]),
         *[membre([(sg*8, 112, 7.6), (sg*8.6, 158, 5.4)]).union(forme([(sg*9-7, 156), (sg*9-8, 165, 1), (sg*9+8, 165, 1), (sg*9+7, 156)])) for sg in (-1, 1)]]
    if fusil == 'epaule': B += [membre([(-19, 26, 6), (-23, 52, 5), (-15, 70, 4)]), membre([(19, 26, 6), (24, 50, 5), (17, 70, 4)]), membre([(sens*16, 84, 3.6), (sens*21, -34, 2.6)]), membre([(sens*21, -34, 1.7), (sens*22.6, -72, .7)])]
    if fusil == 'joue': B += [membre([(-19, 25, 6), (-24, 34, 5), (-6, 26, 4)]), membre([(19, 25, 6), (25, 36, 5), (8, 24, 4)]), Point(3, 20).buffer(5)]
    P_ = place(fondu(unary_union(B), .6), x, y-164*e, e); return G_(P_, c)+lisere(P_, 1.8*e*w, -1.8*e*w, cl)
def neige(y0, tons, graine=3, x0=-20):
    """Un champ de neige, la nuit : de longues lames basses, de plus en plus sombres."""
    r = random.Random(graine); o = ''; n = len(tons)
    for i, c in enumerate(tons):
        y = y0+(1380-y0)*(i/n)**1.5; o += p(poly(lissage([(-20, y+6, 1)]+[(x, y+(4+i*5)*math.sin(x/(110+i*26)+i*2.2+graine)) for x in range(60, 1080, 90)]+[(1100, y+4, 1), (1100, 1400, 1), (-20, 1400, 1)], 5)), c)
    for _ in range(90): y = y0+10+r.random()**.8*(1370-y0); k = (y-y0)/700+.15; x = r.uniform(-20, 1060); l = r.uniform(26, 120)*k; j = min(n-1, int(n*((y-y0)/(1380-y0))**.67)); o += S([(x, y, 1), (x+l*.4, y-4*k), (x+l, y+1, 1), (x+l*.5, y+4*k)], teinte(tons[j], N[1] if r.random() < .5 else NUIT, .16))
    return o


# ------------------------------------------------------------ 12 · la forêt
def p12():
    """La forêt, immense. Tout en bas, au milieu, minuscule : lui, debout sur un tronc, et la foule autour. Pour animer : la caméra avance entre les troncs."""
    r = random.Random(41); s = fond('#0e1519'); s += halo(540, 1010, (760, 610, 470, 350, 250, 165), ('#141c1f', '#1b2424', '#262f28', J[7], J[6], J[4]), 5, 1.02)+halo(540, 1022, (112, 70), (J[3], J[2]), 6, .82)
    for n, w, c, cl, b in ((34, 13, '#2a332c', J[6], 1052), (24, 22, '#1d2624', J[6], 1066), (15, 38, J[9], J[5], 1092)):
        for i in range(n):
            x = (i+.5+r.uniform(-.4, .4))*1180/n-50
            if abs(x-540) < (60 if w < 20 else 118 if w < 30 else 210): continue
            s += arbre(x, b+r.uniform(-6, 6), w*r.uniform(.75, 1.25), -80, c, cl, i*3+n, 1 if x < 540 else -1, 5)
        s += S([(-20, b-4, 1), (180, b-10), (420, b), (640, b-8), (880, b), (1100, b-6, 1), (1100, 1400, 1), (-20, 1400, 1)], {13: J[7], 22: J[7], 38: J[8]}[w])
    # la foule, en demi-cercle ; un homme : 64 de haut ici
    s += el(540, 1106, 330, 26, J[5])+el(540, 1106, 210, 17, J[4])+el(540, 1106, 110, 9, J[3])
    s += S([(486, 1096), (500, 1090), (590, 1092), (600, 1098), (596, 1106), (490, 1106)], NUIT)+G_(place(orateur((62, 100)), 540, 1093, .60), NUIT)
    L = []
    for y in range(1092, 1236, 9):
        k = (y-1040)/62; x = 0
        while x < 640:
            v = 84+max(0, 1-(y-1092)/70)*70 if y < 1172 else 0
            for sg in (-1, 1):
                if x > v: L.append((y+r.uniform(-3, 3), 540+sg*(x+r.uniform(-4, 4)), 58+ (y-1092)*.36))
            x += 17+(y-1092)*.10
    for y, x, t in sorted(L): s += homme(x, y, t, r, lx=max(-1, min(1, (540-x)/120)), tl=2.6+abs(x-540)/95+max(0, y-1130)/40, noir=NUIT, larg=.8)
    # tout devant : les géants de la forêt, le sol noir, les racines
    for x, w, gr in ((40, 136, 3), (236, 74, 12), (872, 88, 21), (1060, 150, 8)): s += arbre(x, 1300, w, -80, NUIT, J[7], gr, 1 if x < 540 else -1, 6)
    s += S([(-20, 1262, 1), (160, 1236), (380, 1262), (600, 1246), (820, 1264), (1100, 1232, 1), (1100, 1400, 1), (-20, 1400, 1)], NUIT)
    for _ in range(90): x = r.uniform(-10, 1090); y = r.uniform(1256, 1366); l = r.uniform(12, 34); s += trait(courbe([(x, y), (x+r.uniform(-6, 6), y-l*.6), (x+r.uniform(-16, 16), y-l)], 4), 3, .8, J[9] if r.random() < .7 else J[7])
    return s+poussiere(46, 240, 420, 840, 1060, 5)


# ------------------------------------------------------------ 14 · l'hiver
def masure(x, b, l, c, r, allume=False, fume=False):
    """Une petite maison du coron, de guingois, le toit chargé de neige."""
    h = l*.60; q = lambda a: r.uniform(-a, a)*l; o = p(poly([(x+q(.01), b+4), (x+q(.02), b-h), (x+l*.5+q(.02), b-h-l*.40), (x+l+q(.02), b-h), (x+l, b+4)]), c)+p(poly([(x+l*.70, b-h-l*.10), (x+l*.70, b-h-l*.52), (x+l*.83, b-h-l*.52), (x+l*.83, b-h)]), c)
    o += S([(x-l*.09, b-h+l*.05, 1), (x+l*.18, b-h-l*.24), (x+l*.48, b-h-l*.50), (x+l*.80, b-h-l*.24), (x+l*1.09, b-h+l*.05, 1), (x+l*.96, b-h+l*.04), (x+l*.74, b-h-l*.13), (x+l*.50, b-h-l*.33), (x+l*.24, b-h-l*.11), (x+l*.03, b-h+l*.05)], N[2] if l > 52 else N[3], n=4)+S([(x+l*.68, b-h-l*.52, 1), (x+l*.76, b-h-l*.60), (x+l*.85, b-h-l*.52, 1)], N[2], n=3)
    v = J[2] if allume else teinte(c, N[4], .35)
    for a in (.16, .60): o += S([(x+l*a, b-h*.36, 1), (x+l*a, b-h*.74, 1), (x+l*(a+.19), b-h*.76, 1), (x+l*(a+.19), b-h*.36, 1)], v if a < .5 or not allume else J[3], n=2)+tr(f'M{x+l*(a+.095):.1f} {b-h*.36:.1f}V{b-h*.75:.1f}', c, max(1, l*.028))
    o += p(poly([(x+l*.40, b+3), (x+l*.40, b-h*.60), (x+l*.55, b-h*.60), (x+l*.55, b+3)]), teinte(c, '#000000', .4))+S([(x-l*.14, b+l*.05, 1), (x+l*.1, b-l*.06), (x+l*.36, b), (x+l*.62, b-l*.07), (x+l*1.12, b+l*.05, 1)], N[3], n=4)
    if fume: X, Y = x+l*.765, b-h-l*.56; o += S([(X-l*.03, Y, 1), (X-l*.05, Y-l*.5), (X+l*.12, Y-l*1.1), (X+l*.02, Y-l*1.7), (X+l*.22, Y-l*2.5, 1), (X+l*.16, Y-l*1.7), (X+l*.24, Y-l*1.1), (X+l*.07, Y-l*.5), (X+l*.05, Y, 1)], N[3], .8)
    return o
def p14():
    """Le coron sous la neige, vu de loin. Presque tout est éteint ; une cheminée fume encore, une fenêtre veille. Pour animer : la neige tombe, les fenêtres s'éteignent une à une, la dernière fumée s'arrête."""
    M.ton('jaune'); r = random.Random(52); s = M.ciel(r=0, bas=420)+pays2(424, 11)+p('M-20 418H1100V1400H-20Z', N[5]); L = []; hz = 300
    rue = lambda y: 540+150*math.sin((y-420)/250)+(y-420)*.10
    for i, y in enumerate((446, 474, 508, 550, 602, 666, 746, 846)):
        l = (y-hz)*.20; x = -30-r.random()*l; s += S([(-20, y-l*.18, 1), (200, y-l*.32), (500, y-l*.20), (800, y-l*.34), (1100, y-l*.2, 1), (1100, 1400, 1), (-20, 1400, 1)], teinte(N[4], N[5], i/7))
        while x < 1100:
            if abs(x+l*.5-rue(y)) > l*.95: L.append((y+r.uniform(-.05, .05)*l, x, l, i))
            x += l*1.10
    al = {(5, 3), (3, 9), (7, 1), (6, 5), (1, 20), (4, 2)}; nb = {}
    for y, x, l, i in sorted(L, key=lambda q: q[0]): nb[i] = nb.get(i, 0)+1; s += masure(x, y, l, teinte('#1c272d', NUIT, i/7), r, (i, nb[i]) in al, (i, nb[i]) == (5, 3))
    s += neige(905, [N[4], N[5], '#1f2c34', '#172229'], 7)
    # une femme et deux enfants rentrent les mains vides ; leurs pas derrière eux. Un adulte ici : .20*1.7/... ≈ 96
    s += M.traces([(300+i*17-i*i*.22, 1290-i*8.6) for i in range(22)], N[6], .62, .36)[0:] if hasattr(M, 'traces') else ''.join(el(round(286+i*17+(i % 2)*5), round(1300-i*10.6-(i % 2)*6), 7.4-i*.16, 3.6-i*.08, N[6]) for i in range(24))
    for x, y, t, g_ in ((706, 1046, 104, 'fichu'), (668, 1054, 66, 'casquette'), (744, 1050, 56, 'fichu')): s += el(x+t*.08, y+2, t*.24, t*.045, NUIT, op=.5)+homme(x, y, t, r, g_, tl=3.4, noir=NUIT, larg=.9)
    return s+nuit(540, 640)+M.flocons(210, 9, c=N[1])


# ------------------------------------------------------------ 15 à 18 · devant la mine
HC, ECH = 520, .30                                             # l'horizon de ces quatre plans, et la taille d'un homme : ECH*(y-HC)
def ht(y): return ECH*(y-HC)+22
def carreau(graine=5):
    """L'aube, la neige, la mine fermée au fond. Les plans 15 à 18 se passent tous ici."""
    M.ton('jaune'); s = M.ciel(r=0, bas=640)+g('', halo(540, 600, (640, 480, 340, 215), ('#2f3b3a', '#444a35', '#5f6034', '#87843a'), 4, .62), .9)+pays2(642, 13, vide=(330, 760)); z = .62
    return s+g(f'translate({540*(1-z):.1f} {644-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False))+neige(642, [N[3], N[4], '#33434c', '#283740', '#1f2c34'], graine)
def p15():
    """Face à face, vus de loin : à gauche, la foule et ses lampes ; à droite, la troupe, toute grise. Entre eux, la neige vide. Pour animer : les lampes tremblent, la foule avance d'un pas."""
    r = random.Random(61); s = carreau(); L = []; y = 752
    while y < 1010:
        t = ht(y); x = -20
        while x < 428+26*math.sin(y/21): L.append((y+r.uniform(-4, 4), x+r.uniform(-5, 5), 'm')); x += t*.27
        x = 1100
        while x > 690+(y-752)*.05: L.append((y, x, 's')); x -= t*.36
        y += t*.20
    for y, x, q in sorted(L):
        t = ht(y)
        if q == 'm': s += homme(x, y, t*r.uniform(.92, 1.06), r, lx=1, tl=2.6+(430-x)/120, lampe_=2 if r.random() < .16 else (1 if x > 390 and r.random() < .4 else 0))
        else: s += soldat(x, y, t, 'epaule', cl=N[2] if x < 760 else N[3])
    s += g('', halo(430, 912, (150, 96), (J[4], J[3]), 5, .34), .22)
    return s+nuit(540, 760)+M.flocons(90, 12, c=N[2])
def ligne(fusil, y=790, n=17, x0=250, x1=830):
    s = ''; t = ht(y)
    for i in range(n): x = mix(x0, x1, i/(n-1)); s += el(x, y+2, t*.17, t*.03, NUIT, op=.5)+soldat(x, y, t, fusil, cl=N[2], w=1.2)
    return s
def p16():
    """Du côté de la foule. Les briques volent par-dessus la neige, vers la ligne de soldats devant la porte. Pour animer : les briques suivent leur courbe, la foule tremble."""
    r = random.Random(66); s = carreau(8)+ligne('epaule')
    for i in range(34):                                                       # les briques, à leur taille, plus petites en s'éloignant
        u = r.uniform(.05, .95); X0 = r.uniform(60, 1020); X1 = mix(X0, 540, .55)+r.uniform(-60, 60); x = mix(X0, X1, u); y = mix(1090, 770, u)-math.sin(math.pi*u)*r.uniform(230, 400); e = mix(.62, .26, u); s += brique_(x, y, r.uniform(0, 180), e)
    for x, y in ((330, 826), (420, 842), (505, 830), (610, 846), (690, 828), (760, 840), (470, 868), (660, 880)): s += el(x+2, y+4, 8, 2.4, NUIT, op=.5)+brique_(x, y, r.uniform(-30, 30), .30)
    y = 1068; L = []
    while y < 1500:
        t = ht(y); x = -30-r.random()*t*.3
        while x < 1110: L.append((y+r.uniform(-5, 5), x)); x += t*.36*r.uniform(.85, 1.15)
        y += t*.30
    for y, x in sorted(L):
        t = ht(y)*r.uniform(.94, 1.06); s += homme(x, y, t, r, lx=max(-.8, min(.8, (540-x)/260)), tl=2.8+abs(x-540)/210+(y-1068)/150, larg=.8)
        if r.random() < .16 and y < 1300: e = t/185; sg = 1 if r.random() < .6 else -1; B = place(bras_((0, 0), 158*sg, 176*sg, 46, 44, (8, 7, 5.4)), x+sg*20*e, y-138*e, e); s += brique_(x+sg*36*e, y-228*e, r.uniform(-40, 40), e*.44)+G_(B, NUIT)+lisere(B, 1.4, -1, J[4])
    return s+nuit(540, 800)
def brique_(x, y, a, e): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({e:.3f})', p('M-24 -11H18V11H-24Z', '#0d1215')+p('M-24 -11L-16 -19H26L18 -11Z', J[3])+p('M18 -11L26 -19V3L18 11Z', J[7]))
def p17():
    """Même endroit. Un trait de fumée court le long de la ligne. Devant, plus personne : des briques, des lampes tombées. Pour animer : la fumée part de gauche à droite, puis les lampes vacillent."""
    r = random.Random(70); s = carreau(8)+ligne('joue'); t = ht(790); L = []
    for i in range(17):
        x = mix(250, 830, i/16)
        for _ in range(9): L.append((x+r.uniform(-22, 22), 790-t*.80+r.uniform(-15, 13), r.uniform(8, 19)))
    s += ''.join(el(round(a+2), round(b+5), round(c*1.05), round(c*.8), N[4]) for a, b, c in L)+''.join(el(round(a), round(b), round(c), round(c*.74), N[1]) for a, b, c in L)+''.join(el(round(a-c*.2), round(b-c*.25), round(c*.5), round(c*.32), N[0]) for a, b, c in L[::2])
    for i in range(17): x = mix(250, 830, i/16)+2; y = 790-t*.79; s += p(poly([(x+(11 if j % 2 == 0 else 4)*math.cos(j*math.pi/6), y+(11 if j % 2 == 0 else 4)*math.sin(j*math.pi/6)) for j in range(12)]), '#fffef2')
    for _ in range(26): x = r.uniform(120, 980); y = r.uniform(850, 1240); e = ht(y)/185*.62; s += el(x+4*e, y+13*e, 34*e, 9*e, NUIT, op=.45)+brique_(x, y, r.uniform(-40, 40), e)
    for _ in range(150): x = r.uniform(40, 1040); y = r.uniform(900, 1370); k = ht(y)/150; s += el(round(x), round(y), round(8*k, 1), round(3.4*k, 1), '#1a262d', op=.7)        # la neige piétinée
    for x, y, a in ((236, 1010, 78), (468, 1096, -70), (742, 1022, 64), (884, 1140, -82), (330, 1206, 80)): s += lampe_a_terre(x, y, a, 1)
    return s+nuit(540, 800)
QUATORZE_L = [(300, 838), (446, 822), (604, 836), (764, 826), (204, 924), (396, 906), (560, 936), (716, 912), (892, 930), (300, 1042), (500, 1060), (796, 1052), (164, 1190), (654, 1206)]
def lampe_a_terre(x, y, a, allume):
    """Une lampe de mineur tombée dans la neige, à l'échelle : un quart d'homme."""
    t = ht(y); e = t*.34/100; s = ''
    if allume: s += g('', halo(x, y-4, (t*.62, t*.42, t*.25), (J[4], J[3], J[2]), int(x), .36), .42)
    else: s += el(x+4, y+3, t*.20, t*.04, NUIT, op=.55)
    q = g(f'translate({x} {y-9*e*2:.1f}) rotate({a}) translate(0 {-34*e:.1f})', lampe(0, 0, e, False)); return s+(q if allume else q.replace(J[2], '#41535c').replace(J[0], '#222e35').replace(J[4], N[1]))
def p18():
    """Même endroit, vide. Quatorze lampes dans la neige, éteintes ; la dernière va mourir. Pour animer : elles s'éteignent l'une après l'autre."""
    r = random.Random(74); s = carreau(8)
    for _ in range(260):                                                      # les pas, dans tous les sens
        x = r.uniform(30, 1050); y = r.uniform(780, 1370); k = ht(y)/150; a = r.uniform(-35, 35); s += g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({k:.2f})', el(0, 0, 9, 3.6, '#1a262d')+el(13, -5, 9, 3.6, '#1a262d'), .75)
    for i, (x, y) in enumerate(QUATORZE_L):
        v = i == 10; s += lampe_a_terre(x, y, (0, 82, -74, 12, 78, -8, -84, 70, 0, -80, 6, 84, -76, 80)[i], v)
        if not v: t = ht(y); s += p(poly(lissage([(x, y-t*.14, 1), (x+t*.05, y-t*.32), (x-t*.03, y-t*.52), (x+t*.06, y-t*.72), (x+t*.03, y-t*.92, 1), (x+t*.10, y-t*.72), (x+t*.02, y-t*.52), (x+t*.09, y-t*.32), (x+t*.03, y-t*.14, 1)], 5)), N[2], op=.5)
    return s+nuit(520, 940)+M.flocons(120, 15, c=N[2])


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (12, 14, 15, 16, 17, 18)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
