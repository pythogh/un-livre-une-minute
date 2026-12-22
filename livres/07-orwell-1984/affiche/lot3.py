"""Livre 7 · lot 3, plans 16 à 27 (38,4 à 65 s).
15 → 16 la caméra monte au tableau · 16 → 18 il tombe, l'écran prend la pièce · 18 → 19 l'image se déchire entre eux et découvre la salle · 19 → 23 une seule scène, la lumière agit
23 → 24 le ruban ne bouge pas, on descend · 24 → 25 la porte s'ouvre · 25 → 27 la cage vient à nous"""
import sys
from lot2 import *
from lot2 import _f, _pts
import lot2 as L2
from shapely.geometry import LineString, Polygon as Pg, box
from shapely.ops import unary_union
from shapely import affinity
import cage as CG
from cage import table3d
from volume import *
MOT = L2.MOT


# ------------------------------------------------------------ 16 à 18 : le tableau, puis l'écran
def ecran_mur(a, v=0.):
    """L'écran caché derrière la gravure. a : lumière qui déborde ; v : la voix, elle bat."""
    if a <= 0: return ''
    s = ''
    for d, n in ((190, 0), (120, 1), (60, 2)): s += trou(cadre(246-d*a, -560-d*a, 580+2*d*a, 716+2*d*a), cadre(246, -560, 580, 716)).replace(NO, f'url(#l{n})')
    e = 10+16*v; s += p(cadre(246-e*a, -560-e*a, 580+2*e*a, 716+2*e*a), teinte(TU, PA, .3+.6*v))
    s += p(cadre(262, -544, 548, 684), NO)+p(cadre(262, -544, 548, 9), '#39404d')+p('M300 -500Q536 -522 772 -500Q792 -200 772 98Q536 118 300 98Q280 -200 300 -500Z', TU)+p('M322 -478Q536 -498 750 -478Q768 -200 750 76Q536 94 322 76Q304 -200 322 -478Z', TC)+p('M352 -448Q536 -466 720 -448Q734 -200 720 46Q536 62 352 46Q338 -200 352 -448Z', PA)
    return s+p('M300 -500Q536 -522 772 -500Q792 -200 772 98Q536 118 300 98Q280 -200 300 -500Z', 'url(#ba)', op=.45)
def eclats(t, t0):
    """Le verre du cadre se brise : des éclats en volume, qui tombent et restent au sol."""
    u = t-t0; r = random.Random(5); s = ''
    for i in range(26):
        a = r.uniform(-2.9, -.25); v = r.uniform(500, 1500); x0, y0 = 540+r.uniform(-260, 260), 640+r.uniform(-220, 260); x, y = x0+v*C(a)*u, y0+v*S(a)*u+1700*u*u; sol = 960+r.uniform(0, 330)
        z = r.uniform(26, 92); w = r.uniform(-9, 9); T = (-v*S(a)+math.sqrt(max(0, (v*S(a))**2+4*1700*(sol-y0))))/(2*1700)
        if u > T: x = x0+v*C(a)*T+40*C(a)*(1-math.exp(-5*(u-T))); y = sol; w *= T
        else: w *= u
        P = [(z*C(w+q), z*(.45 if u > T else .8)*S(w+q)) for q in (0, 1.9, 3.9)]; s += p(poly([(x+a_+7, y+b_+10) for a_, b_ in P]), TF)+p(poly([(x+a_, y+b_) for a_, b_ in P]), (TC, PA, TU)[i % 3])+tr('M%.0f %.0fL%.0f %.0f' % (x+P[0][0], y+P[0][1], x+P[1][0], y+P[1][1]), PA, 4)
    return s
def piece(t):
    """La chambre du plan 15, entière : table, porte, les deux amants, le vieil homme."""
    a = rampe(39.45, 39.95, t)*.55 if t < 41.48 else 1; v = max([math.exp(-6*(t-x)) for x in (40.54, 40.62, 41.10, 41.38) if t >= x] or [0]) if t < 41.6 else .6+.1*S(9*t)
    u = max(0, t-41.46); chute_ = min(2600*u*u, 742)-abs(amorti(u-.534, 60, 6, 13)); rot = 9*sort(0, .2, u)+16*rampe(.1, .5, u)-17*rampe(.5, .95, u); tremble = 5*v*S(60*t)*(39.5 < t < 41.47)
    br = t > 41.86; k = rampe(41.5, 42.15, t); T_ = f'translate({tremble:.1f} {min(chute_, 1500):.1f}) rotate({rot:.1f} 330 -540)'
    s = virer(L2.chambre15(t, couple=t < 41.55, tableau=T_, derriere=ecran_mur(a, v)), k)
    # lui devant, puis eux
    d = rampe(42.75, 43.9, t); px = 1410; s += g(f'translate({px} 1130) scale({1.34:.2f})', p('M-60 0L-300 210H-200L60 0Z', '#05080b')+antiquaire(d, t))+tr('M%.0f 1126L%.0f 1130' % (px-240, px-330), '#5a2a26', 0.1)
    if br: s += eclats(t, 41.86)
    return s
def amants(t, qui='wj'):
    s = ''
    if 'w' in qui: s += p('M-150 1600L-420 1900H-140L-30 1600Z', '#05080b')+g(f'translate({-60+2*S(1.3*t):.1f} 1600) scale(2.15)', winston()+tr('M-34 -322Q0 -306 34 -322', '#39404d', 4)+p('M49 -318C66 -306 76 -288 79 -250L82 -214L77 -214C74 -262 66 -294 46 -312Z', TC))
    if 'j' in qui: s += g(f'translate({196+2*S(1.3*t+1):.1f} 1600) scale(2.12)', julia(t=t)+p('M42 -304C58 -294 66 -262 66 -214L61 -214C60 -258 54 -286 38 -298Z', TC))
    return s


# ------------------------------------------------------------ 25 à 27 : la pièce, l'ombre qui change, la cage
def U(*G): return unary_union([LineString(a).buffer(r) if len(a) > 1 else Point(a[0]).buffer(r) for a, r in G])
def _formes():
    n = lambda P: [q[:2] for q in lissage([tuple(a) for a in P], 6)][:-5]
    bo = Pg([(-190, -250), (190, -250), (206, 40), (-206, 40)]).buffer(12)
    ar = [Point(0, -120).buffer(92), affinity.scale(Point(0, -250).buffer(124), 1, 1.12)]
    for sg in (-1, 1):
        for a, b, c in (((60, -170), (250, -330), (390, -90)), ((70, -140), (290, -210), (440, 40)), ((70, -110), (250, -60), (330, 130)), ((50, -80), (150, 20), (170, 170))): ar.append(LineString([(sg*a[0], a[1]), (sg*b[0], b[1]), (sg*c[0], c[1])]).buffer(15))
    ar = unary_union(ar)
    se = unary_union([LineString(n([(-330, 90, 1), (-200, 130), (0, 60), (190, 120), (290, 40), (200, -60), (0, -50), (-140, -110), (-120, -230), (0, -290), (70, -380, 1)])).buffer(38), affinity.rotate(affinity.scale(Point(110, -410).buffer(62), 1.35, .8), 25), LineString([(170, -400), (250, -370)]).buffer(6), LineString([(250, -370), (290, -390)]).buffer(5), LineString([(250, -370), (286, -346)]).buffer(5)])
    ra = unary_union([Pg(n([(-250, 90, 1), (-270, -40), (-180, -190), (0, -230), (130, -200), (230, -150), (330, -60), (372, -16, 1), (330, 14), (220, 30), (200, 92, 1)])), affinity.rotate(affinity.scale(Point(150, -222).buffer(50), .8, 1.1), 20), affinity.rotate(affinity.scale(Point(212, -188).buffer(36), .8, 1.15), 25), LineString(n([(-240, 60, 1), (-340, 96), (-430, 40), (-470, -90), (-420, -190, 1)])).buffer(13), LineString([(120, 80), (150, 104)]).buffer(18), LineString([(-160, 86), (-110, 104)]).buffer(20)])
    return [np.asarray(contour(list(G.buffer(.1).exterior.coords)[:-1])) for G in (bo, ar, se, ra)]
FORMES = _formes()
def ombre25(t):
    T = ((58.42, 58.80, 0, 1), (59.18, 59.60, 1, 2), (60.18, 60.72, 2, 3))
    f = FORMES[0]
    for a, b, i, j in T:
        if t >= a: f = FORMES[i]*(1-rampe(a, b, t))+FORMES[j]*rampe(a, b, t)
    y = f[:, 1:]; return f+np.c_[7*np.sin(3*t+y/90), 5*np.sin(2.4*t+f[:, :1]/110)]
CY = 850
def salle101(t, rec=1.):
    """La pièce nue : une table, la chose couverte, et son ombre au mur."""
    s = p(cadre(-300, -300, 1700, 2000), TN)+p(poly([(540+600*C(a), 470+520*S(a)) for a in np.linspace(0, 6.28, 60)]), TF)+p(poly([(540+510*C(a), 470+440*S(a)) for a in np.linspace(0, 6.28, 60)]), TU)+p(poly([(540+400*C(a), 480+350*S(a)) for a in np.linspace(0, 6.28, 60)]), 'url(#l1)')
    r = random.Random(3)
    for x, y in ((40, 200), (980, 120), (930, 700), (120, 640)): s += tr(f'M{x} {y}l{r.randint(20, 60)} {r.randint(40, 90)}l{r.randint(-50, -10)} {r.randint(30, 70)}', '#0a2b30', 5)
    f = ombre25(t)+np.array([[1500*rampe(61.25, 62.05, t)**2, 0]]); k = 1.02+.03*S(1.3*t); s += p(poly([(540+x*k, 600+y*k) for x, y in f]), '#071518')
    s += p(cadre(-300, 960, 1700, 1000), '#0c363b')+p(cadre(-300, 950, 1700, 16), '#071518')
    for i in range(-7, 8): s += tr(f'M{540+i*110} 966L{540+i*330} 1500', '#082a2e', 5)
    return s


# ------------------------------------------------------------ le montage
def dessin(t):
    if t < 38.4: return L2.dessin(t)
    if t < 45.5:                                                # 16 à 19, une seule pièce
        a = douce(38.4, 39.55, t); b = rampe(41.62, 42.75, t); c = douce(43.55, 44.4, t)
        z = mix(mix(mix(1.05, 1.0, a)*(1+.07*_f(39.3, 41.7, t)), .56, b), .74, c); cx = mix(mix(540, 700, b), 90, c); cy = mix(mix(mix(640, -285, a), 330, b), 940, c); sy = mix(640, 680, a); ch = amorti(t-41.86, 26, 7, 46)
        T_ = f'translate(540 {sy+ch:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})'; base = piece(t)
        if t < 44.42: return g(T_, base+(amants(t) if t > 41.5 else ''))
        # 19 : un mur roule entre eux deux, de tout son poids. Derrière lui, elle ; devant, lui, déjà dans la salle carrelée
        o = _f(44.42, 45.20, t); o = o*o*(3-2*o)*.75+o*.25; e = douce(45.10, 46.15, t); Kw = 2.15*z; X0, Y0 = 540+z*(-60-cx), 680+z*(1600-cy); X1, Y1 = PI.V3(-2.0, 0, 8.2); K1 = FO20/8.2*1.76/400
        X, Y, K = mix(X0, X1, e), mix(Y0, Y1, e), zoom(Kw, K1, e); Z = K/K1; w20 = g(f'translate({X:.2f} {Y+5*math.exp(-9*(t-45.2))*S(55*t)*(t > 45.2):.2f}) scale({Z:.4f}) translate({-X1:.2f} {-Y1:.2f})', salle20(t))
        if t >= 45.22: return w20
        bas = Y+Z*(PI.V3(0, 0, PI.ZB)[1]-Y1); x = mix(1340, -170, o); L_ = 150
        s = g(T_, base+amants(t, 'j'))+p(poly([(x-60, -20), (x+20, -20), (x+20, bas), (x-190, 1400), (x-520, 1400), (x-260, bas)]), '#05080b', op=.55*rampe(0, .15, o))
        s += clip(poly([(x+L_, -20), (1100, -20), (1100, 1400), (x+L_-150, 1400), (x+L_, bas)]), w20)+p(poly([(x+L_, bas), (x+L_+36, bas), (x+L_-90, 1400), (x+L_-240, 1400)]), '#05080b', op=.6)
        # le chant : une tranche de béton et d'acier, éclairée de côté
        s += p(cadre(x, -20, L_, bas+20), TF)+p(cadre(x, -20, 26, bas+20), TC)+p(cadre(x+26, -20, 10, bas+20), TU)+p(cadre(x+L_-34, -20, 34, bas+20), TN)+p(cadre(x+52, -20, 40, bas+20), '#176167')+''.join(el(round(x+72, 1), y+5, 11, 11, '#0a2b30')+el(round(x+72, 1), y, 11, 11, TC) for y in range(40, int(bas)-20, 130))
        s += p(cadre(x-8, bas-26, L_+16, 26), NO)+p(cadre(x-8, bas-26, L_+16, 5), TF)+p(poly([(x-6, bas), (x+L_, bas), (x+L_-150, 1400), (x-190, 1400)]), '#071518')
        return s+g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', winston(ruban=t if o > .5 else False)+tr('M-52 -314C-72 -298 -80 -250 -79 -176', TC, 5))
    if t < 55.35:                                               # 20 à 23
        s = salle20(t); k = douce(48.3, 49.95, t)*(1-douce(49.95, 50.8, t)); r_ = trap(53.4, 55.3, t, .3); xw, yw = ruban_pos()
        z = zoom(lent(t)+.30*k, 2.6, r_); q = 1-1/(z) if r_ > 0 else 0; q = 1-(1-(z-1.09)/(2.6-1.09))*1/z*1.09 if r_ > 0 else 0
        cx, cy = mix(540, 300, k), mix(680, 640, k)
        return cam20(cx, cy, xw, yw, q, z, r_, s)
    if t < 58.05: return scene24(t)                             # 24
    if t < 65.05: return scene25(t)                             # 25 à 27


FO20 = 1270
def ruban_pos():
    X, Y = PI.V3(-2.0, 0, 8.2); k = FO20/8.2*1.76/400; return X+k*.9*74, Y-k*150
def lent(t): return 1+.09*_f(44.42, 53.5, t)
def salle20(t, lui=True):
    b = sort(47.15, 47.8, t); d = _f(47.70, 48.25, t)*1.0; m = 6.6*(1-sort(45.35, 47.0, t)); fo = rampe(49.95, 50.2, t)*(1-rampe(52.0, 52.8, t))
    w = _f(50.5, 51.0, t)*(1-_f(51.9, 52.6, t)); x = .55*S(3.4*(t-50.5))*w+.03*S(1.5*t); du = rampe(50.75, 51.25, t)*(1-rampe(52.2, 52.9, t))
    return PI.plan20(t, b, d if t < 49 else 1, m, x, du, fo, rampe(52.3, 53.9, t)**1.5, lui=lui)
def cam20(cx, cy, xw, yw, q, z, r_, s): return g(f'translate(540 {mix(680, 640, r_):.1f}) scale({z:.4f}) translate({-mix(cx, xw, q):.2f} {-mix(cy, yw-100, q):.2f})', s)
def scene23(t, lui=True):
    """La fin du plan 23, telle quelle, que la caméra laisse sur sa gauche."""
    xw, yw = ruban_pos(); return cam20(540, 680, xw, yw, 1, 2.6, 1, salle20(t, lui))


# ------------------------------------------------------------ 25 à 28 : la pièce et la cage
def cam25(t):
    """On s'approche de la cage jusqu'à sa porte : un vrai travelling, le mur du fond grandit moins vite qu'elle."""
    k = trap(60.95, 62.70, t); d = mix(zoom(2.35, .66, k), 0, 0)*(1-.03*_f(58.2, 60.95, t)*(1-k))-.03*_f(62.7, 65.05, t); q = (2.35-d)/(2.35-.66); q = min(1, max(0, q))
    return Cam((0, .25, -CG.D), d, mix(9, 0, q), 0, 1150, 540, mix(850, 680, q)), d, q
def scene25(t, lui=True):
    cam, d, q = cam25(t); kf = (2.35+2.2)/(d+2.2); s = g(f'translate(540 {mix(480, 640, q):.1f}) scale({kf:.4f}) translate(-540 -480)', salle101(t)); T = CG.ACIER
    n = rampe(62.45, 62.85, t); l = rampe(62.85, 63.45, t)*(1-rampe(64.30, 64.95, t))
    y = cam.pt((0, -.08, -.42))[1]; s += p(cadre(-10, y, 1110, 1700), '#0a2b30', op=rampe(.25, .6, q)) if q > .25 else ''
    s += table3d(cam)+(p(cadre(-10, -10, 1110, 1400), '#05080b', op=n) if n > 0 else '')+(CG.arriere(cam, t, 1-n, 1-n, 1) if n < 1 else '')
    if l > 0:                                                  # sa place à elle : une lumière, Julia derrière les barreaux
        X, Y = cam.pt((0, .012, .02)); K = cam.ech((0, .012, .02)); s += clip(cadre(-10, -10, 1110, Y+18), ''.join(el(540, round(Y-.21*K), round((r+.006*S(3.3*t+i))*K), round((r*1.12+.006*S(3.3*t+i))*K), teinte('#05080b', c, l)) for i, (r, c) in enumerate(((.33, TN), (.25, TF), (.175, TU), (.105, '#5fc9c8')))))
        s += cam.face(rect_sol(-CG.W, -CG.D, CG.W, CG.D, .012), teinte('#05080b', '#0c363b', l))+p(poly([(X-60, Y-6), (X+60, Y-6), (X+150, Y+130), (X-150, Y+130)]), '#05080b', op=.8*l)
        s += g(f'translate({X+4*S(2.1*t):.2f} {Y+8:.1f}) rotate({1.4*S(2.1*t+.6):.2f}) scale({.435*K/385:.4f})', julia(ceinture=False, t=t).replace('#241317', NO).replace('#5a2a26', '#2a3140')+CEINT+p('M42 -304C58 -294 66 -262 66 -214L61 -214C60 -258 54 -286 38 -298Z', TC), min(1, 1.5*l))
    s += CG.dessus(cam, CG.tons(1-.75*n))+CG.devant(cam, 1)
    a = 2.35-d; k = 1.75/(1.75-a) if a < 1.68 else 0           # lui, devant nous : on le dépasse
    if lui and 0 < k < 9: s += dos(t, 540-254*k, 680+712*k, 1.28*k)
    return s
def dos(t, x, y, k, pas=0.):
    """Winston de dos, au premier plan, coupé par le bas de l'image. pas : il marche, le corps monte et penche."""
    a = 5.6*t; return g(f'translate({x+6*k*pas*S(a):.1f} {y-9*k*pas*abs(S(a)):.1f}) rotate({.9*pas*S(a):.2f}) scale({k:.4f} {k*(1+.005*S(2.1*t)):.4f})', winston(ruban=t)+tr('M-52 -314C-72 -298 -80 -250 -79 -176', TC, 5)+tr('M-34 -322Q0 -306 34 -322', '#39404d', 4))


# ------------------------------------------------------------ 24 : un pan du mur s'ouvre devant lui ; le couloir, la porte 101
LC, XM, HC, DM = 4.5, 1.25, 2.75, 1270/PI.ZB*2.6               # longueur, demi-largeur, hauteur ; pixels par mètre sur le mur de la cellule
def porte_cote(cam, sg, za, zb, num):
    """Une porte dans l'épaisseur du mur : ébrasement, vantail, guichet, rivets, poignée ; son numéro en drapeau."""
    X, E, h = sg*XM, sg*(XM+.17), 2.08; V = lambda x, y, z: (x, y, z); s = cam.face([(X, 0, za), (X, 0, zb), (X, h, zb), (X, h, za)], '#05080b')
    s += cam.face([(E, 0, za), (E, 0, zb), (E, h, zb), (E, h, za)], '#1a6c71')+cam.face([(X, 0, zb), (E, 0, zb), (E, h, zb), (X, h, zb)], TU)+cam.face([(X, h, za), (X, h, zb), (E, h, zb), (E, h, za)], '#0a2b30')
    for y0, y1 in ((.12, .82), (.92, 1.30)): s += cam.face([(E, y0, za+.12), (E, y0, zb-.12), (E, y1, zb-.12), (E, y1, za+.12)], '#0c363b')+cam.face([(E-sg*.02, y0+.04, za+.16), (E-sg*.02, y0+.04, zb-.16), (E-sg*.02, y1-.04, zb-.16), (E-sg*.02, y1-.04, za+.16)], TF)
    s += cam.face([(E-sg*.03, 1.45, za+.28), (E-sg*.03, 1.45, zb-.28), (E-sg*.03, 1.72, zb-.28), (E-sg*.03, 1.72, za+.28)], '#05080b')+''.join(cylindre(cam, (E-sg*.035, 1.45, z), (E-sg*.035, 1.72, z), .010, ('#0a1f23', TU, TC)) for z in np.linspace(za+.34, zb-.34, 4))
    s += cylindre(cam, (E-sg*.07, .98, za+.13), (E-sg*.07, 1.20, za+.13), .018, ('#0a1f23', TU, TC, PA))
    for z in (za-.05, zb+.05): s += cam.face([(X-sg*.02, 0, z-.05), (X-sg*.02, 0, z+.05), (X-sg*.02, h+.1, z+.05), (X-sg*.02, h+.1, z-.05)], '#2a9a9c')
    s += cam.face([(X-sg*.02, h, za-.1), (X-sg*.02, h, zb+.1), (X-sg*.02, h+.1, zb+.1), (X-sg*.02, h+.1, za-.1)], '#2a9a9c')
    z = (za+zb)/2; x0, x1 = sorted((X, X-sg*.52)); q = boite(cam, x0, 2.2, z, x1, 2.5, z+.06, TF, PA, TC, TC); K = cam.ech((X, 2.2, z)) if cam.z((X, 2.2, z)) > .15 else 0
    if K: d, w = lettres(num, 100, SANS); a, b = cam.pt(((x0+x1)/2, 2.255, z)); u = .0027*K; q += g(f'translate({a-w*u/2:.1f} {b:.1f}) scale({u:.4f})', p(d, NO))
    return s, q
SANS = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def couloir24(cam, t, o, dedans):
    r = random.Random(6); lum = lambda z: max(0, 1-min(abs(z-a) for a in (.75, 2.25, 3.75))/.75); s = ''
    s += cam.face([(-XM, HC, 0), (XM, HC, 0), (XM, HC, LC), (-XM, HC, LC)], '#0c363b')+cam.face(rect_sol(-XM, 0, XM, LC), '#0d2a2f')
    for i in range(12):
        for j in range(5):
            z = i*.375; x = -XM+j*.5; s += cam.face(rect_sol(x, z, x+.5, z+.375), teinte('#0d2a2f' if (i+j) % 2 else '#123c42', TU, .42*lum(z+.19)*(1-abs(x+.25)/1.6)))
    for sg in (-1, 1):
        for i in range(12):
            for j in range(8):
                z, y = i*.375, j*.344; s += cam.face([(sg*XM, y+.008, z+.008), (sg*XM, y+.008, z+.367), (sg*XM, y+.336, z+.367), (sg*XM, y+.336, z+.008)], teinte(r.choice(('#0f3f45', '#124950', '#0d3a40')), TU, (.12+.5*lum(z+.19))*(.35+.65*y/HC)*(1 if sg < 0 else .7)))
    for a in (.75, 2.25, 3.75): s += cam.face([(-.34, HC-.01, a-.3), (.34, HC-.01, a-.3), (.34, HC-.01, a+.3), (-.34, HC-.01, a+.3)], TC)+cam.face([(-.27, HC-.015, a-.25), (.27, HC-.015, a-.25), (.27, HC-.015, a+.25), (-.27, HC-.015, a+.25)], PA)
    # le mur du bout et la porte 101
    M = lambda x0, y0, x1, y1, c, z=LC: cam.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], c); w, h = .70, 2.10
    s += M(-XM, 0, XM, HC, TN)+M(-w-.13, 0, w+.13, h+.13, '#05080b')+M(-w-.09, 0, w+.09, h+.09, '#2a9a9c'); q = M(-w, 0, w, h, '#05080b')+(dedans if o > 0 else '')
    x = 2*w*o; z = LC+.10; q += M(-w+x, 0, w+x, h, TF, z)+M(-w+x-.0, 0, -w+x+.035, h, TC, z)+M(-w+x+.14, .14, w+x-.12, .95, '#0c363b', z)+M(-w+x+.17, .17, w+x-.15, .92, '#1a6c71', z)
    q += ''.join(el(*[round(v, 1) for v in cam.pt((-w+x+b, y, z))], round(.014*cam.ech((0, 1, z)), 1), round(.014*cam.ech((0, 1, z)), 1), TC) for b in (.09, 1.33) for y in np.arange(.12, 2.05, .19))
    d, wl = lettres('101', 100, SANS); a, b = cam.pt((x, 1.26, z)); u = .0058*cam.ech((0, 1, z)); q += g(f'translate({a-wl*u/2:.1f} {b:.1f}) scale({u:.4f})', p(d, PA))+cylindre(cam, (-w+x+.09, .98, z-.05), (-w+x+.09, 1.22, z-.05), .018, ('#0a1f23', TU, TC, PA))
    A, B_ = cam.pt((-w, h, LC)), cam.pt((w, 0, LC)); s += clip(cadre(A[0], A[1], B_[0]-A[0], B_[1]-A[1]), q)
    s += M(-w-.0, 0, -w+.0, h, NO); E = [porte_cote(cam, -1, 1.05, 1.95, '99'), porte_cote(cam, 1, 2.45, 3.35, '100')]
    return s+E[1][0]+E[0][0]+E[1][1]+E[0][1]
YB = 640+2.6*(PI.V3(0, 0, PI.ZB)[1]-(ruban_pos()[1]-100))     # le pied du mur, à la fin du plan 23
def scene24(t):
    D0_ = 1150/DM; h0 = (YB-640)/DM; k = trap(55.50, 57.98, t, .25); zc = mix(-D0_, LC-.92, k); cy = mix(640, 680, k); cam = Cam((0, mix(h0, 1.36, k), zc+1), 1, 0, 0, 1150, 540, cy); dist = LC-zc; o2 = sort(57.05, 57.6, t); o1 = sort(55.36, 55.86, t); s = ''
    y0 = cy-680*.92/dist*1; ded = g(f'translate(540 {cy:.2f}) scale({.92/dist:.4f}) translate(-540 -680)', fin(scene25(t, False), .92/dist)) if o2 > 0 else ''
    C_ = couloir24(cam, t, o2, ded) if o1 > 0 else ''; w, h = .74, 2.22
    if zc < -.55:
        Z = D0_/-zc; base = g(f'translate(540 {cy:.2f}) scale({Z:.4f}) translate(-540 -640)', scene23(t, False)); s = base
        if o1 > 0:
            x1 = -w+2*w*o1; (a, b), (c, d) = cam.pt((-w, h, 0)), cam.pt((x1, 0, 0)); s += cam.face([(-w*1.02, 0, 0), (x1*1.02, 0, 0), (x1*1.9+.1, 0, -2.6), (-w*1.9, 0, -2.6)], TU, op=.42)
            s += p(cadre(a-9*Z, b-9*Z, 2*w*DM*Z+18*Z, d-b+9*Z), '#05080b', op=min(1, o1*6))+clip(cadre(a, b, c-a, d-b), C_)
            if o1 < 1: s += cam.face([(x1, 0, 0), (x1, 0, .16), (x1, h, .16), (x1, h, 0)], TC)+clip(cadre(c, b, max(.1, cam.pt((w, 0, 0))[0]-c), d-b), g(f'translate({2*w*DM*o1*Z:.1f} 0)', base))
            s += cam.face([(-w, 0, 0), (-w, 0, .16), (-w, h, .16), (-w, h, 0)], '#0a2b30')
    else: s = C_
    e = douce(55.55, 56.5, t); f = douce(56.7, 58.05, t); x, y, K = mix(mix(YX, 500, e), 286, f), mix(mix(YY, 1500, e), 1392, f), mix(mix(YK, 2.05, e), 1.28, f)
    om = rampe(55.4, 55.9, t)*(1-e); s += p(poly([(x-60*K, y), (x+50*K, y), (x+20*K, y+420), (x-190*K, y+420)]), '#05080b', op=.75*om) if om > 0 else ''
    return s+dos(t, x, y, K, rampe(55.6, 55.9, t)*(1-rampe(57.6, 58.0, t)))
_v = PI.V3(-2.0, 0, 8.2); YX, YY, YK = 540+2.6*(_v[0]-ruban_pos()[0]), 640+2.6*(_v[1]-ruban_pos()[1]+100), 2.6*FO20/8.2*1.76/400


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 38.4, 65.05, motifs=MOT, instants=A or None)
