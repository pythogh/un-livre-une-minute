"""Livre 7 · plans 7 et 8 : la chambre vue d'en haut. L'écran éclaire tout, sauf un coin ; il y est assis, son cahier ouvert. La caméra descend jusqu'à la page."""
from volume import *
from shapely.geometry import Polygon as Pg, box
from affiche import _f
X0, X1, Z0, Z1, HM = -2.3, 2.6, -1.4, 4.8, 2.6                   # la pièce
XP, ZP = -.52, 3.0                                             # la cloison qui fait l'angle mort
SX, SZ0, SZ1 = X1, 1.9, 3.0                                    # l'écran, au mur de droite
YT = .74; BX, BZ0, BZ1, LP_, TP = -1.46, 3.93, 4.55, .45, .055   # la table ; le cahier : reliure, bas, haut, largeur de page, épaisseur
PXM = 1080/.385                                                # pixels par mètre quand la page emplit l'image
XC, ZC = BX+.235, 4.24
FILS = (190, 370, 550, 730, 910)


def camera(e, t):
    """e : 0 vue de la pièce, 1 la page plein cadre."""
    d0, d1 = 7.0, 1150/PXM; d = zoom(d0, d1, e); q = 1-(d-d1)/(d0-d1); T0 = np.array([.12+.05*math.sin(.7*t), 0., 2.35]); T1 = np.array([XC, YT+TP, ZC])
    return Cam(T0+(T1-T0)*q, d, mix(63, 90, q**1.5))
ECLAIRE = Pg([(SX, SZ0), (SX, Z0), (X0, Z0), (X0, ZP+(XP-X0)*(ZP-SZ0)/(SX-XP)), (XP, ZP), (XP, Z1), (SX, Z1)])          # ce que l'écran voit ; la cloison cache le reste
def sur_sol(cam, G, c, y=0., **k):
    s = ''
    for h in getattr(G, 'geoms', [G]):
        if h.geom_type == 'Polygon' and not h.is_empty: s += cam.face([(x, y, z) for x, z in list(h.exterior.coords)[:-1]], c, **k)
    return s


def planche_sol(cam, lit):
    c1, c2 = (TU, '#2b9da0') if lit else ('#131821', '#10141c'); s = cam.face(rect_sol(X0, Z0, X1, Z1), c1); r = random.Random(4)
    for i in range(20):
        x = X0+i*.25; s += cam.face(rect_sol(x, Z0, x+.125, Z1), c2) if i % 2 else ''
        for k in range(4): z = r.uniform(Z0, Z1); s += cam.fil([(x, 0, z), (x+.25, 0, z)], TF if lit else '#0b0e14', .012)
        s += cam.fil([(x, 0, Z0), (x, 0, Z1)], TF if lit else '#0b0e14', .012)
    return s
def ombre_portee(cam, G, h, c=TN, **k):
    """Ombre au sol d'un volume de base G et de hauteur h, éclairé par l'écran (placé à 1,5 m)."""
    L = (SX, (SZ0+SZ1)/2); f = h/(1.55-h) if h < 1.4 else 6; H = Pg([(x+(x-L[0])*f, z+(z-L[1])*f) for x, z in list(G.exterior.coords)[:-1]]); return sur_sol(cam, G.union(H).convex_hull.intersection(box(X0, Z0, X1, Z1)), c, **k)


def page_y(u): return YT+.014+TP*(1-math.exp(-u/.035))*(1-.10*(u/LP_)**2)
def cahier3d(cam, o, clair):
    """Le cahier sur la table. o : 0 fermé, 1 ouvert : la couverture tourne, deux feuillets la suivent. clair : la page prend la lumière."""
    pa, po = teinte('#aeb6b0', PA, clair), teinte('#838c88', '#cfd3c9', clair); s = ''; e = .016; ro, rf, rn = teinte('#a52b18', VE, clair), teinte('#6d1b0f', VF, clair), '#3a0f08'
    s += cam.face([(BX-LP_*o-.05, YT+.001, BZ0-.07), (BX+LP_+.02, YT+.001, BZ0-.07), (BX+LP_+.02, YT+.001, BZ1-.02), (BX-LP_*o-.05, YT+.001, BZ1-.02)], '#05070a', op=.8)
    s += boite(cam, BX-.004, YT, BZ0-e, BX+LP_+e, YT+.014, BZ1+e, ro, rf, rf, rf)                     # le plat du dessous
    # le bloc de feuilles, sa tranche striée
    U = np.linspace(0, LP_, 26); s += cam.face([(BX, YT+.014, BZ0)]+[(BX+u, page_y(u), BZ0) for u in U]+[(BX+LP_, YT+.014, BZ0)], po)
    for k in range(1, 6): s += cam.fil([(BX+u, YT+.014+(page_y(u)-YT-.014)*k/6, BZ0-.001) for u in U[2::3]], teinte('#5c6461', '#9aa19a', clair), .0022)
    s += cam.face([(BX+LP_, YT+.014, BZ0), (BX+LP_, YT+.014, BZ1), (BX+LP_, page_y(LP_), BZ1), (BX+LP_, page_y(LP_), BZ0)], po)
    for a, b in zip(U, U[1:]):                                 # la page se creuse vers la reliure
        q = math.exp(-((a+b)/2)/.045); s += cam.face([(BX+a, page_y(a), BZ0), (BX+b+.001, page_y(b), BZ0), (BX+b+.001, page_y(b), BZ1), (BX+a, page_y(a), BZ1)], teinte(pa, '#4d5654', min(1, q*.95)))
    return s, (pa, po, ro, rf)
def lignes(cam, t, clair):
    s = ''; V = lambda X, Y: (XC+(X-540)/PXM, page_y(max(0, XC+(X-540)/PXM-BX)), ZC-(Y-680)/PXM); c = teinte('#5d7f7f', TF, clair)
    for n, y in enumerate(FILS):
        P = [(x, y+5*math.sin(1.3*t+n+x*.004)*(x+40)*(1120-x)/3.4e5*clair) for x in range(-80, 1131, 55)]; s += cam.fil([V(*a) for a in P if XC+(a[0]-540)/PXM-BX > .012], c, 6/PXM)
    return s+cam.fil([V(118, y) for y in (-180, 680, 1540)], teinte('#8d6a60', '#e9a08d', clair), 6/PXM)
def tournant(cam, o, cols):
    """La couverture et deux feuillets en mouvement, puis posés à gauche."""
    pa, po, ro, rf = cols; s = ''; R = []
    for k, (ret, dur) in enumerate(((0, .72), (.16, .74), (.26, .74))):
        q = _f(ret, ret+dur, o); th = math.pi*q*q*(3-2*q); L = LP_ if k else LP_+.016; n = 12; b = 1.0*math.sin(th) if k else 0; P = [(BX, YT+.014+(.012 if k == 0 else 0)+TP*(1-th/math.pi)*.98+(.005*k if th > 1.6 else 0))]
        for i in range(n): a = th+b*((i+.5)/n-.62); P.append((P[-1][0]+L/n*math.cos(a), max(YT+.004+.008*k, P[-1][1]+L/n*math.sin(a))))
        R.append((k, th, P))
    ordre = sorted(R, key=lambda q: q[1]) if o < .5 else R      # à droite la couverture est dessus, à gauche elle est dessous
    g_ = [q for q in R if q[1] > math.pi/2]; d_ = [q for q in R if q[1] <= math.pi/2][::-1]
    for k, th, P in g_+d_:
        z0, z1 = (BZ0-.016, BZ1+.016) if k == 0 else (BZ0, BZ1); dessous = th > math.pi/2
        for (xa, ya), (xb, yb) in zip(P, P[1:]):
            n = math.hypot(xb-xa, yb-ya) or 1; j = abs(xb-xa)/n; base = (po if dessous else ro) if k == 0 else pa; s += cam.face([(xa, ya, z0), (xb, yb, z0), (xb, yb, z1), (xa, ya, z1)], teinte('#3b4442' if base != ro else rf, base, .30+.70*j))
        s += cam.fil([(x, y, z0) for x, y in P], rf if k == 0 else po, .012 if k == 0 else .003)
        if k == 0 and not dessous and th < .5:                  # l'étiquette
            (xa, ya), (xb, yb) = P[4], P[9]; s += cam.face([(xa, ya+.002, 4.30), (xb, yb+.002, 4.30), (xb, yb+.002, 4.42), (xa, ya+.002, 4.42)], pa)+cam.face([(P[1][0], P[1][1]+.002, z0), (P[1][0]+.02, P[1][1]+.002, z0), (P[1][0]+.02, P[1][1]+.002, z1), (P[1][0], P[1][1]+.002, z1)], rf)
    return s


def gouttiere(q):
    """Le creux de la reliure, au bord gauche de la page plein cadre ; q : force."""
    U = np.linspace(0, LP_, 26); f = lambda u: 540+(BX+u-XC)*PXM
    return ''.join(p('M%.1f -10H%.1fV1400H%.1fZ' % (f(a)-1, f(b)+1, f(a)-1), teinte(PA, '#4d5654', q*min(1, .95*math.exp(-((a+b)/2)/.045)))) for a, b in zip(U, U[1:]) if f(b) > -5 and a < .25)
def membre(cam, P, R, c0, c1):
    """Un volume rond le long d'une ligne : l'ombre d'abord, puis la partie éclairée, décalée vers le haut."""
    q = [(np.array(a, float)+(np.array(b, float)-np.array(a, float))*u, ra+(rb-ra)*u) for a, b, ra, rb in zip(P, P[1:], R, R[1:]) for u in np.linspace(0, 1, 34)]; s = ''
    for dy, k, c in ((0, 1, c0), (.25, .82, teinte(c0, c1, .5)), (.45, .55, c1)):
        for a, r in q: x, y = cam.pt(a); e = r*cam.ech(a); s += el(round(x-.25*dy*e, 1), round(y-dy*e*.7, 1), round(e*k, 1), round(e*k, 1), c) if cam.z(a) > .1 else ''
    return s
def assis(cam, t, v):
    """Winston, assis de dos, penché sur la table, vu d'en haut : la chaise, le dos rond, les avant-bras posés devant le cahier. Pas de mains."""
    x, z = BX+.0, 3.44; b = .007*math.sin(2*t); c0, c1 = '#0b0e14', '#262f3e'; s = disque(cam, (x+.06, .002, z-.05), .36, '#070a0e', rz=.30)
    for sg in (-1, 1): s += membre(cam, [(x+sg*.21, 1.0+b, z+.10), (x+sg*.37, YT+.09, z+.27), (x+sg*.10, YT+.06, z+.42)], (.085, .068, .055), c0, c1)
    for i, y in enumerate(np.linspace(.42, 1.13, 26)):
        k = i/25; w = mix(.20, .27, min(1, k/.7)) if k < .7 else .27*math.sqrt(max(.12, 1-((k-.7)/.34)**2)); s += disque(cam, (x, y+b*k, z+.13*k*k), w, teinte(c0, c1, k**1.3), rz=w*.62)
    s += cam.fil([(x+.255*C_(a), 1.0+b, z+.09+.16*S_(a)) for a in np.linspace(-1.15, .75, 9)], TF, .012)
    q = (x, 1.27+b, z+.22); X, Y = cam.pt(q); e = cam.ech(q)*.112
    s += el(round(X, 1), round(Y+.35*e, 1), round(.62*e, 1), round(.7*e, 1), c0)+''.join(el(round(X-d*e, 1), round(Y-d*1.1*e, 1), round(r*e, 1), round(r*1.06*e, 1), c) for d, r, c in ((0, 1, '#6d7773'), (.08, .88, '#98a29d'), (.17, .68, '#bfc7c0'), (.25, .42, '#d9ded6')))
    s += tr('M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (X-.1*e, Y-.75*e, X+.5*e, Y-.5*e, X+.45*e, Y+.3*e), '#7d8782', max(1, .07*e))
    # le dossier de sa chaise, devant son dos
    for d in (-.20, .20): s += cylindre(cam, (x+d, .02, z-.24), (x+d, .98, z-.29), .022, (NO, '#2a3140', '#4a5468'))
    return s+''.join(boite(cam, x-.21, y, z-.285, x+.21, y+.07, z-.26, '#4a5468', '#2a3140', NO, NO) for y in (.62, .76, .90))


def chaise3d(cam, x, z, c1, c2, c3):
    s = ''
    for a, b in ((x-.2, z+.2), (x+.2, z+.2), (x-.2, z-.2), (x+.2, z-.2)): s += cylindre(cam, (a, 0, b), (a, .46, b), .02, (c3, c2))
    s += boite(cam, x-.23, .45, z-.23, x+.23, .50, z+.23, c1, c2, c2, c2)
    for b in (z-.2, z+.2): s += cylindre(cam, (x-.21, .5, b), (x-.27, 1.0, b), .02, (c3, c2))
    return s+boite(cam, x-.29, .84, z-.22, x-.25, 1.0, z+.22, c1, c2, c2, c2)


def scene(t, l=1., o=0., e=0.):
    """l : la lumière s'ouvre ; o : le cahier ; e : la descente."""
    cam = camera(e, t); s = p('M-20 -20H1100V1400H-20Z', '#0a0c11'); v = rampe(.5, 1, l); clair = rampe(.45, 1, e); G = ECLAIRE; v = l; l_ = l
    s += planche_sol(cam, False)
    if e < .9 and l > .01:
        zone = ''.join(poly(cam.pol([(x, 0, z) for x, z in list(h.exterior.coords)[:-1]])) for h in getattr(G, 'geoms', [G]) if h.geom_type == 'Polygon' and not h.is_empty)
        tapis = box(-1.0, .7, .75, 2.5); lit_ = box(1.28, .0, 2.5, 1.55); ch = box(-.25, 1.55, .21, 2.0)
        q = planche_sol(cam, True)+cam.face(rect_sol(-1.0, .7, .75, 2.5, .004), TC)+cam.face(rect_sol(-.9, .8, .65, 2.4, .005), TF)+cam.face(rect_sol(-.82, .88, .57, 2.32, .006), '#8fcfcd')
        q += ombre_portee(cam, ch, .48)+ombre_portee(cam, box(-.52, 1.55, -.46, 2.0), 1.0)+ombre_portee(cam, lit_, .5)+sur_sol(cam, G, 'url(#l0)')
        s += g('', clip(zone, q), l) if l < 1 else clip(zone, q)
    # murs : au fond, à gauche, à droite
    lum = lambda a, b: teinte(a, b, v); s += cam.face([(X0, 0, Z1), (XP, 0, Z1), (XP, HM, Z1), (X0, HM, Z1)], '#161b25')+cam.face([(XP, 0, Z1), (X1, 0, Z1), (X1, HM, Z1), (XP, HM, Z1)], lum('#161b25', TC))
    for i in range(16): x = XP+.1+i*.2; s += cam.face([(x, 0, Z1), (x+.1, 0, Z1), (x+.1, HM, Z1), (x, HM, Z1)], lum('#141922', '#93d0ce')) if x+.1 < X1 else ''
    s += cam.face([(XP, 0, Z1), (X1, 0, Z1), (X1, .12, Z1), (XP, .12, Z1)], lum('#0d1118', TF))
    zl = ZP+(XP-X0)*(ZP-SZ0)/(SX-XP); s += cam.face([(X0, 0, Z0), (X0, 0, Z1), (X0, HM, Z1), (X0, HM, Z0)], '#11151d')+cam.face([(X0, 0, Z0), (X0, 0, zl), (X0, HM, zl), (X0, HM, Z0)], lum('#11151d', '#45bcbd'))+cam.face([(X0, 0, Z0), (X0, 0, zl), (X0, .12, zl), (X0, .12, Z0)], lum('#0d1118', TF))
    s += cam.face([(X1, 0, Z0), (X1, 0, Z1), (X1, HM, Z1), (X1, HM, Z0)], lum('#0e1219', TN))
    # l'écran
    s += cam.face([(X1-.05, .95, SZ0-.1), (X1-.05, .95, SZ1+.1), (X1-.05, 2.1, SZ1+.1), (X1-.05, 2.1, SZ0-.1)], '#05070a')+cam.face([(X1-.06, 1.03, SZ0), (X1-.06, 1.03, SZ1), (X1-.06, 2.02, SZ1), (X1-.06, 2.02, SZ0)], teinte('#0e1219', PA, min(1, l*1.4)))
    if e < .97:
        # la fenêtre du fond et une étagère
        s += cam.face([(.35, .95, Z1-.01), (1.55, .95, Z1-.01), (1.55, 2.15, Z1-.01), (.35, 2.15, Z1-.01)], NO)+cam.face([(.42, 1.02, Z1-.02), (1.48, 1.02, Z1-.02), (1.48, 2.08, Z1-.02), (.42, 2.08, Z1-.02)], TN)+cam.fil([(.95, 1.0, Z1-.03), (.95, 2.1, Z1-.03)], NO, .05)+cam.fil([(.4, 1.6, Z1-.03), (1.5, 1.6, Z1-.03)], NO, .05)+boite(cam, .28, .90, Z1-.16, 1.62, .95, Z1, lum('#1b212c', PA), lum('#161b25', TC), TF, TF)
        # l'alcôve : la table, le cahier
        s += boite(cam, -2.18, 0, 3.80, -.72, YT, 4.70, '#1c222e', '#0f131b', '#0c1016', '#0c1016')
    else: s += cam.face(rect_sol(-2.18, 3.80, -.72, 4.70, YT), '#1c222e')
    for i in range(9): z = 3.85+i*.1; s += cam.fil([(-2.18, YT+.001, z), (-1.6, YT+.001, z+.012*math.sin(i*2)), (-.72, YT+.001, z)], '#141922', .008)
    b_, cols = cahier3d(cam, o, clair); s += b_+(lignes(cam, t, clair) if o > .02 else '')+tournant(cam, o, cols)
    if e < .9:
        s += boite(cam, -.98, YT, 4.32, -.80, YT+.16, 4.50, '#2a3140', '#1b212c', '#141922', '#141922')+disque(cam, (-.89, YT+.165, 4.41), .055, '#0b0e14')       # l'encrier
        s += assis(cam, t, v)
        # la cloison, plus haute que lui : c'est elle qui fait l'ombre
        s += boite(cam, XP, 0, ZP, XP+.16, HM, Z1, lum('#232a36', PA), lum('#161b25', '#45bcbd'), '#0f131b', lum('#161b25', TC))
        # le lit et la chaise vide
        L_ = lambda a, b: teinte(a, b, v); s += boite(cam, 1.28, .12, .0, 2.5, .46, 1.55, L_('#1b212c', TF), L_('#12161e', TN), L_('#161b25', TC), TN)+boite(cam, 1.25, .46, .95, 2.52, .52, 1.55, L_('#232a36', PA), L_('#1b212c', PO), L_('#1b212c', PA), PO)+boite(cam, 1.40, .52, 1.10, 2.36, .62, 1.48, L_('#2a3140', '#ffffff'), L_('#1b212c', PO), L_('#1b212c', PA), PO)
        s += ''.join(cylindre(cam, (x, 0, z), (x, h, z), .03, (NO, '#2a3140', '#4a5468')) for x in (1.26, 2.52) for z, h in ((1.58, .95), (-.03, .75)))+cylindre(cam, (1.26, .92, 1.58), (2.52, .92, 1.58), .025, (NO, '#2a3140', '#4a5468'))+cylindre(cam, (1.26, .72, -.03), (2.52, .72, -.03), .025, (NO, '#2a3140', '#4a5468'))
        s += chaise3d(cam, -.02, 1.78, L_('#1b212c', TN), L_('#12161e', NO), NO)
    return s


def cahier_pres(t):
    """Dans l'angle, tout près : son épaule noire s'écarte, le cahier est ouvert sur la table. On se penche jusqu'à la page."""
    e = _f(21.95, 23.55, t); e = e*e*e*(e*(6*e-15)+10); a = _f(20.7, 21.95, t); T0 = np.array([BX+.07+.03*(1-a), YT+.02, 4.215]); T1 = np.array([XC, YT+TP, ZC])
    d0 = 1.16-.07*a*(2-a); cam = Cam(T0+(T1-T0)*e, zoom(d0, 1150/PXM, e), mix(50, 90, e), mix(-9+3*a, 0, e)); s = p('M-20 -20H1100V1400H-20Z', '#07090d')
    s += cam.face(rect_sol(-3, 3.72, 0, 5.2, YT), '#171c26'); r = random.Random(8)
    for i in range(13):                                        # la table : des planches, des veines
        z = 3.72+i*.115; s += cam.face(rect_sol(-3, z, 0, z+.109, YT+.0005), ('#1b212c', '#181d27', '#1e2531')[i % 3])
        for k in range(5): x = r.uniform(-2.6, -.3); w = r.uniform(.15, .5); q = z+r.uniform(.02, .09); s += cam.fil([(x+w*u, YT+.001, q+.006*math.sin(9*u+i)) for u in np.linspace(0, 1, 7)], '#12161e', .0022)
    x, y = cam.pt((BX, YT, 4.24)); K = cam.ech((BX, YT, 4.24)); s += el(round(x), round(y), round(.95*K), round(.75*K), 'url(#gP)', op=.42)       # la page éclaire la table
    o = mix(.52, 1, rampe(20.95, 22.0, t)); b_, cols = cahier3d(cam, o, 1); s += b_+lignes(cam, t, 1)+tournant(cam, o, cols)
    if e < .8:                                                 # le porte-plume, posé à côté
        A, B_ = np.array([BX+.56, YT+.014, 4.02]), np.array([BX+.70, YT+.014, 4.42]); s += cam.face([A+(-.012, -.013, -.02), A+(.03, -.013, -.03), B_+(.04, -.013, -.02), B_+(0, -.013, 0)], '#05070a', op=.7)+cylindre(cam, A, B_, .011, ('#4a140c', VF, VE, '#f0876c'))+cylindre(cam, A-(B_-A)*.16, A, .006, ('#2a3140', '#8b95a5', PA))
    m = douce(20.62, 21.75, t)
    if m < 1:                                                  # lui : une épaule, une nuque, à contre-jour de la page
        X = mix(330, -760, m); s += g(f'translate({X:.1f} {2570+30*m+6*math.sin(2*t):.1f}) rotate({-5*m:.2f}) scale(6.2)', winston(c='#0b0d12', cheveux='#8d9691')+p('M49 -318C66 -306 76 -288 79 -250L82 -214L77 -214C74 -262 66 -294 46 -312Z', TF)+tr('M-34 -322Q0 -306 34 -322', '#232a36', 2))
    n = 1-rampe(20.62, 21.0, t); return s+(p('M-20 -20H1100V1400H-20Z', '#07090d', op=n) if n > 0 else '')
