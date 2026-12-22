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
import porte101 as P1
from cage import table3d
from volume import *
MOT = L2.MOT


# ------------------------------------------------------------ 16 à 18 : le tableau, puis l'écran
def ecran_mur(a, v=0.):
    """L'écran caché derrière la gravure. a : lumière qui déborde ; v : la voix, elle bat."""
    if a <= 0: return ''
    s = ''
    s = lueur(246, -560, 580, 716, 420*a, 'gT')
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
    s = p(cadre(-2500, -2500, 6000, 6000), TN)+p(poly([(540+600*C(a), 470+520*S(a)) for a in np.linspace(0, 6.28, 60)]), TF)+p(poly([(540+510*C(a), 470+440*S(a)) for a in np.linspace(0, 6.28, 60)]), TU)+el(540, 480, 480, 420, 'url(#gP)')
    r = random.Random(3)
    for x, y in ((40, 200), (980, 120), (930, 700), (120, 640)): s += tr(f'M{x} {y}l{r.randint(20, 60)} {r.randint(40, 90)}l{r.randint(-50, -10)} {r.randint(30, 70)}', '#0a2b30', 5)
    f = ombre25(t)+np.array([[1500*rampe(61.25, 62.05, t)**2, 0]]); k = 1.02+.03*S(1.3*t); s += p(poly([(540+x*k, 600+y*k) for x, y in f]), '#071518')
    s += p(cadre(-2500, 960, 6000, 4000), '#0c363b')+p(cadre(-2500, 950, 6000, 16), '#071518')
    for i in range(-7, 8): s += tr(f'M{540+i*110} 966L{540+i*330} 1500', '#082a2e', 5)
    return s


# ------------------------------------------------------------ le montage
def dessin(t):
    if t < 38.4: return L2.dessin(t)
    if t < 47.0:                                                # 16 à 19, une seule pièce
        a = douce(38.4, 39.55, t); b = rampe(41.62, 42.75, t); c = douce(43.55, 44.4, t)
        z = mix(mix(mix(1.05, 1.0, a)*(1+.07*_f(39.3, 41.7, t)), .56, b), .74, c); cx = mix(mix(540, 700, b), 90, c); cy = mix(mix(mix(640, -285, a), 330, b), 940, c); sy = mix(640, 680, a); ch = amorti(t-41.86, 26, 7, 46)
        T_ = f'translate(540 {sy+ch:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})'; base = piece(t)
        if t < 44.42: return g(T_, base+(amants(t) if t > 41.5 else ''))
        return separation(t, z, cx, cy, T_, base)
    if t < 55.35:                                               # 20 à 23
        s = salle20(t); k = douce(48.3, 49.95, t)*(1-douce(49.95, 50.8, t)); r_ = trap(53.4, 55.3, t, .3); xw, yw = ruban_pos()
        z = zoom(lent(t)+.30*k, 2.6, r_); q = 1-1/(z) if r_ > 0 else 0; q = 1-(1-(z-1.09)/(2.6-1.09))*1/z*1.09 if r_ > 0 else 0
        cx, cy = mix(540, 300, k), mix(680, 640, k)
        return cam20(cx, cy, xw, yw, q, z, r_, s)
    if t < 58.05: return scene24(t)                             # 24
    if t < 65.05: return scene25(t, False)                      # 25 à 27


FO20 = 1270
def ruban_pos():
    X, Y = PI.V3(-2.0, 0, 8.2); k = FO20/8.2*1.76/400; return X+k*.9*74, Y-k*150
def lent(t): return 1+.09*_f(44.42, 53.5, t)
def separation(t, z, cx, cy, T_, base):
    """19 → 20 : une seule ombre fait tout. Elle entre par la droite, avale Julia puis la chambre ; quand elle se retire, on est dans la salle carrelée et l'ombre est un homme."""
    Kw = 2.15*z; X0, Y0 = 540+z*(-60-cx), 680+z*(1600-cy); X1, Y1 = PI.V3(-2.0, 0, 8.2); K1 = FO20/8.2*1.76/400; e = _f(44.75, 46.98, t); e = e*e*e*(e*(6*e-15)+10)
    X, Y, K = mix(X0, X1, e), mix(Y0, Y1, e), zoom(Kw, K1*lent(47.0), e); L_ = lent(47.0); X, Y = mix(X0, 540+L_*(X1-540), e), mix(Y0, 680+L_*(Y1-680), e); Z = K/K1
    pose = lambda s: g(f'translate({X:.2f} {Y:.2f}) scale({Z:.4f}) translate({-X1:.2f} {-Y1:.2f})', s)
    o = _f(44.42, 45.24, t); moi = g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', winston(ruban=t if o > .55 else False)+tr('M-52 -314C-72 -298 -80 -250 -79 -176', TC, 5))
    if o >= 1: return pose(salle20(t, gros=zoom(5.2, 1, sort(45.24, 46.75, t)))) if t < 46.75 else pose(salle20(t))
    q = o*o*(3-2*o)*.6+o*.4; G = PI.silhouette_party(0, 0, sorti=0); k = mix(330, 960, q*q); gx, gy = mix(1990, 560, q), mix(1050, 960, q); f = lambda P, d=0: poly([(gx+(x-1.9)*k-d, gy-(y-2.2)*k) for x, y in P])
    s = g(T_, base+amants(t, 'j')); H_ = list(G.exterior.coords)[:-1]
    return s+p(f(H_, 60), '#05080b', op=.35)+clip(f(H_), pose(PI.plan20(t, lui=False, noir=True)))+moi
def salle20(t, lui=True, gros=1.):
    b = sort(47.15, 47.8, t); d = _f(47.70, 48.25, t)*1.0; m = 0; fo = rampe(49.95, 50.2, t)*(1-rampe(52.0, 52.8, t))
    w = _f(50.5, 51.0, t)*(1-_f(51.9, 52.6, t)); x = .55*S(3.4*(t-50.5))*w+.03*S(1.5*t); du = rampe(50.75, 51.25, t)*(1-rampe(52.2, 52.9, t))
    return PI.plan20(t, b, d if t < 49 else 1, m, x, du, fo, rampe(52.3, 53.9, t)**1.5, lui=lui, gros=gros, sorti=douce(46.25, 47.25, t))
def cam20(cx, cy, xw, yw, q, z, r_, s): return g(f'translate(540 {mix(680, 640, r_):.1f}) scale({z:.4f}) translate({-mix(cx, xw, q):.2f} {-mix(cy, yw-100, q):.2f})', s)
def scene23(t, lui=True):
    """La fin du plan 23, telle quelle, que la caméra laisse sur sa gauche."""
    xw, yw = ruban_pos(); return cam20(540, 680, xw, yw, 1, 2.6, 1, salle20(t, lui))


# ------------------------------------------------------------ 25 à 28 : la pièce et la cage
def cam25(t):
    """On s'approche de la cage jusqu'à sa porte : un vrai travelling, le mur du fond grandit moins vite qu'elle."""
    k = trap(60.95, 62.70, t); d = mix(zoom(2.35, .66, k), 0, 0)*(1-.03*_f(58.2, 60.95, t)*(1-k))-.03*_f(62.7, 65.05, t); q = (2.35-d)/(2.35-.66); q = min(1, max(0, q))
    return Cam((0, .25, -CG.D), d, mix(9, 0, q), 0, 1150, 540, mix(850, 680, q)), d, q
def _julia():
    m = [(14, -314), (44, -304), (64, -274), (66, -214), (62, -160), (50, -150), (46, -168), (42, -196), (58, -150), (58, -70), (48, -10, 1), (54, 0, 1), (8, 0, 1), (6, -70)]
    G = Pg([q[:2] for q in lissage(sym(m)[:14]+[(0, -138, 1)]+sym(m)[14:], 8)]).buffer(0); return G.union(affinity.scale(Point(0, -310).buffer(1), 35, 58)).buffer(2)
def _tas(): return unary_union([affinity.scale(Point(x, 0).buffer(1), rx, ry) for x, rx, ry in ((-70, 92, 74), (30, 110, 92), (110, 70, 58))]).intersection(box(-400, -400, 400, 0))
def _bord(G, n=160):
    """Contour ramené à n points, partant du bas, dans le même sens."""
    c = np.array(max(getattr(G, 'geoms', [G]), key=lambda a: a.area).exterior.coords)[:-1]; l = LineString(np.vstack([c, c[:1]])); c = np.array([l.interpolate(i/600, True).coords[0] for i in range(600)])
    if Pg(c).exterior.is_ccw: c = c[::-1]
    i = np.argmin(abs(c[:, 0])+(-c[:, 1])*3); c = np.roll(c, -i, 0); return c[np.linspace(0, 599, n).astype(int)]
JULIA, TAS = _bord(_julia()), _bord(_tas())
def mix_formes(A, B, k): return A*(1-k)+B*k
def scene25(t, lui=True):
    cam, d, q = cam25(t); kf = (2.35+2.2)/(d+2.2); s = g(f'translate(540 {mix(480, 640, q):.1f}) scale({kf:.4f}) translate(-540 -480)', salle101(t)); T = CG.ACIER
    y = cam.pt((0, -.08, -.42))[1]; s += p(cadre(-10, y, 1110, 1700), '#0a2b30', op=rampe(.25, .6, q)) if q > .25 else ''
    tas = rampe(62.40, 62.95, t); s += table3d(cam)+CG.arriere(cam, t, 1, 1 if t < 63.0 else 0, 1-rampe(62.7, 62.95, t), tas)
    if t > 62.62:                                              # les rats se tassent ; leur masse se redresse : c'est Julia, à sa place à lui
        X, Y = cam.pt((0, .014, -.05)); K = .43*cam.ech((0, .014, -.05))/385; k = sort(62.95, 63.62, t); m = rampe(62.62, 62.95, t); f = mix_formes(TAS, JULIA, k)*[1, mix(m, 1, k)]; w = np.sin(f[:, 1]/38+7*t)*6*S(math.pi*k)
        s += p(poly([(X-70*K, Y), (X+70*K, Y), (X+120*K, Y+46*K), (X-120*K, Y+46*K)]), '#05080b', op=.6*k)
        fig = p(poly([(X+K*(x+a), Y+K*y) for (x, y), a in zip(f, w)]), NO); o = rampe(63.50, 63.85, t); c = rampe(63.45, 63.95, t)
        s += fig if o < 1 else ''
        if o > 0: s += g(f'translate({X:.2f} {Y:.2f}) rotate({1.3*S(2.1*(t-63.5))*o:.2f}) scale({K:.4f})', julia(ceinture=False, t=t).replace('#241317', NO).replace('#5a2a26', '#2a3140')+p('M42 -304C58 -294 66 -262 66 -214L61 -214C60 -258 54 -286 38 -298Z', TC), o)
        if c > 0: s += g(f'translate({X:.2f} {Y:.2f}) rotate({1.3*S(2.1*(t-63.5))*o:.2f}) scale({K:.4f})', clip(cadre(-60, -230, 120*c, 150), CEINT))
    s += CG.dessus(cam, CG.ACIER)+CG.devant(cam, 1)
    a = 2.35-d; k = 1.75/(1.75-a) if a < 1.68 else 0           # lui, devant nous : on le dépasse
    if lui and 0 < k < 9: s += dos(t, 540-254*k, 680+712*k, 1.28*k)
    return s
def dos(t, x, y, k, pas=0.):
    """Winston de dos, au premier plan, coupé par le bas de l'image. pas : il marche, le corps monte et penche."""
    a = 5.6*t; return g(f'translate({x+6*k*pas*S(a):.1f} {y-9*k*pas*abs(S(a)):.1f}) rotate({.9*pas*S(a):.2f}) scale({k:.4f} {k*(1+.005*S(2.1*t)):.4f})', winston(ruban=t)+tr('M-52 -314C-72 -298 -80 -250 -79 -176', TC, 5)+tr('M-34 -322Q0 -306 34 -322', '#39404d', 4))


# ------------------------------------------------------------ 24 : la lampe s'allume sur la porte 101 ; elle s'ouvre, on le dépasse, on entre
DM = 1270/PI.ZB*2.6; YB = 640+2.6*(PI.V3(0, 0, PI.ZB)[1]-(ruban_pos()[1]-100))     # pixels par mètre, et pied du mur, à la fin du plan 23
def scene24(t):
    D0_ = 1150/DM; l = rampe(55.36, 55.52, t)*(1-.5*rampe(55.54, 55.58, t)*(1-rampe(55.60, 55.68, t))); ouv = _f(55.95, 57.25, t); ouv = ouv*ouv*ouv*(ouv*(6*ouv-15)+10); k = _f(56.15, 58.05, t); k = trap(55.62, 58.05, t, .4)
    zf = P1.MUR-.92; zc = mix(-D0_, zf, k); xc = .46*S(math.pi*min(1, k/.98))**1.2 if k < .98 else 0; cy = mix(640, 680, k); cam = Cam((xc, mix((YB-640)/DM, 1.36, k), zc+1), 1, 0, 0, 1150, 540, cy)
    cam.balance = 3.1*t; Zm = D0_/max(.05, -zc); mur = lambda s: g(f'translate({cam.pt((0, cam.o[1], 0))[0]:.2f} {cy:.2f}) scale({Zm:.4f}) translate(-540 -640)', s); s = p(cadre(-10, -10, 1110, 1400), '#0a2024')+mur(scene23(t, False)) if t < 56.9 else p(cadre(-10, -10, 1110, 1400), '#0c363b')+mur(scene23(56.9, False))
    dist = P1.MUR-zc; ax = cam.pt((0, cam.o[1], P1.MUR))[0]; ded = g(f'translate({ax:.2f} {cy:.2f}) scale({.92/dist:.4f}) translate(-540 -680)', fin(scene25(t, False), .92/dist)) if ouv > 0 else ''
    if l <= 0: return s+qui24(t, cam, l)
    x, y = cam.pt((0, 2.5, -.1)); K = cam.ech((0, 2.5, -.1)); q = el(round(x), round(y+.5*K), round(2.3*K), round(2.2*K), 'url(#gT)', op=.8)
    q += cam.face([(-.75, 0, -.1), (.75, 0, -.1), (1.5, 0, -1.9), (-1.5, 0, -1.9)], TF, op=.45)+P1.ouverture(cam, ded)+P1.chambranle(cam)+P1.lampe(cam, l)
    if ouv > 0: w = 2*P1.W*S(min(math.pi/2, math.radians(112)*ouv)); a = P1.W-w; q += cam.face([(a, 0, -.07), (P1.W, 0, -.07), (P1.W+1.3, 0, -3.0), (a-.9*ouv, 0, -3.0)], TU, op=.55*min(1, ouv*3))       # la lumière de la pièce coule au sol
    q += P1.porte(cam, ouv, l); return s+(g('', q, l) if l < 1 else q)+qui24(t, cam, l)
def qui24(t, cam, l):
    """Lui, debout, sans un geste : c'est nous qui avançons et qui le dépassons."""
    r0 = 1150/DM*8.2/PI.ZB; zw = -1150/DM+r0; xw = (YX-540)*r0/1150; d = zw-cam.o[2]
    if d < .28: return ''
    x, y = cam.pt((xw, (YB-640)/DM-(YY-640)*r0/1150, zw)); K = YK*r0/d; s = p(poly([(x-60*K, y), (x+50*K, y), (x+80*K, y+520), (x-190*K, y+520)]), '#05080b', op=.75*l) if y < 1360 else ''
    return s+dos(t, x, y, K)
_v = PI.V3(-2.0, 0, 8.2); YX, YY, YK = 540+2.6*(_v[0]-ruban_pos()[0]), 640+2.6*(_v[1]-ruban_pos()[1]+100), 2.6*FO20/8.2*1.76/400


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 38.4, 65.05, motifs=MOT, instants=A or None)
