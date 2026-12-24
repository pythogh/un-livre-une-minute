"""Livre 10 · la place de Grasse : un lieu, une foule, une caméra. Plans 1 à 4 et 23 à 28."""
from monde import *
C0 = Cam(0, 3.55, 790)                                                          # la planche 1, qui sert de modèle
RS_, ES = 250, 176                                                               # le soleil : même taille, même hauteur dans le ciel, pour toute la place
NUS = ((240, -230, 300, 20, 5), (860, -130, 270, 17, -5), (700, -330, 240, 14, 5), (300, -1880, 300, 20, 5), (800, -1520, 280, 18, -5))
SKP = (PEAU, CREME, '#f3dccf', '#f5e2d6', '#f7e8dd')
def aube(t): return douce(7.6, 8.45, t)                                          # le ciel de Grasse devient celui de Paris, pendant qu'on lève les yeux
def ciel_p(c, t, cs=0., nu=0.):
    a = aube(t) if t < 20 else 0; el_ = mix(ES, 4, cs)
    return ciel(c, el_, RS_, mc(mc(CB1, ['#3a0f14', '#4a1418', '#5c1a1e', '#7a2326', '#a53a2d'], cs), SKP, a) if nu <= 0 else mc(['#3a0f14', '#4a1418', '#5c1a1e', '#7a2326', '#a53a2d'], ['#1c070d', '#240a0f', '#4a1418', '#7a2326', '#a53a2d'], nu), teinte(teinte(teinte('#66191d', '#2a0b10', cs), PEAU, a), '#1c070d', nu), .40, NUS if t < 20 else NUS[:3], teinte(teinte('#a53a2d', '#4a1418', cs), CREME, a), t, soleil_=teinte(IVO, '#eb9a80', cs))
@lru_cache(8)
def _bati(cols, g1, g2):
    a, b, c, d, e, n, v = cols; L = []
    for x, y, w, h, i, q, al in ((196, 930, 176, 420, 3, (a, b, c), ()), (62, 960, 190, 600, 4, (d, c, e), ((1, 2),)), (-60, 1080, 236, 900, 5, (n, e, NN), ((2, 4),)), (330, 912, 150, 300, 6, (a, b, c), ())):
        s = maison(0, 0, w, h, *q, i, al, ca=v)+R(-w/2, 0, w, 40, q[0])
        for sg in (-1, 1): L.append((*ref(C0, 540+sg*(540-x), y, 1), s if sg < 0 else g('scale(-1 1)', s)))
    s = dep(-540, -852, grasse(852, g1, g2))+R(-900, 40, 1800, 60, g2); L.append((*ref(C0, 540, 860, 1), s)); return L
def bati(L, cs=0.):
    for X, Z, m, Y, s in _bati(tuple(mc(CJ, CS, cs)), teinte('#8f2d27', '#5c1a1e', cs), teinte('#7a2326', '#4a1016', cs)): L.pose(X, Z, m, s)
ZE = 16.0; _e = ref(C0, 540, 860, .60, ZE); ME, YE_ = _e[2], _e[3]                  # l'échafaud
def echafaud(L, t, vide=False):
    s = (lambda: clip(f'M-900 -1500H2000V{905+YE_/ME:.0f}H-900Z', A1.supplice(min(max(t, .01), 6.3)))) if not vide else (lambda: ''.join(R(540+sg*q-13, 935, 26, YE_/ME-30, NUI) for sg in (-1, 1) for q in (110, 310))+R(160, 905, 760, 34, NUI)+R(160, 905, 760, 6, PEAU))
    L.pose(0, ZE, ME, lambda: dep(-540, -905-YE_/ME, s()))
def _foule():
    r = random.Random(11); P = []; j = 0; z = 1.7
    while z < 15.2:
        if not 11.0 < z < 12.4:                                                  # une rue traverse la foule : c'est par là que passe le carrosse
            w = .64*z+2.2; n = int(2*w/.345)
            for i in range(n): P.append((-w+(i+(.5 if j % 2 else 0))*.345+r.uniform(-.06, .06), z+r.uniform(-.10, .10), r.choice((0, 0, 0, 2, 3, 0, 2, 1)), r.uniform(.94, 1.08), r.uniform(0, 6.3), r.uniform(0, 1)))
        z += .62; j += 1
    return P
FOULE = _foule()
def poser_foule(L, t, ou=None, pre=lambda z: 0., cs=0., tour=0., dep_=None):
    """ou(X, Z) → (X, Z, en mouvement) : quand on se pousse, on marche ; dep_ : la foule s'en va, de profil."""
    c = L.c
    for i, (X, Z, ty, e, ph, u) in enumerate(FOULE):
        d = Z-c.z
        if d < .75 or abs(X-c.x) > .64*d+1.6 and not ou: continue
        X2, Z2, m = ou(X, Z, u) if ou else (X, Z, 0)
        d = Z2-c.z
        if d < .75 or abs(X2-c.x) > .62*d+1.2: continue
        f = round(min(1, max(0, (Z-2.5)/13)), 1); co, li = teinte(teinte(NUI, BOR, .62*f), NN, .35*cs), teinte(teinte(PEAU, BOR, .22+.36*f), '#8a3230', .6*cs)
        if c(X2, 1.9*e, Z2)[1] > 1375: continue
        y = .012*S(1.6*t+ph)+.03*m*abs(S(7*t+ph)); a = 1.6*S(.9*t+ph)+tour*(9+7*S(ph))+2.5*m*S(7*t+ph)
        L.pose(X2, Z2, MT*e, g(f'rotate({a:.1f})', corps(ty, co, li)), Y=y)


# ------------------------------------------------------------ 1 à 4
ZC, ZL = 11.7, 8.0                                                                 # le carrosse, dans sa rue ; lui
def cam14(t): return camera(t, [(-1, -.4, 3.60, 790), (1.5, .55, 3.50, 786), (3.1, 2.0, 2.55, 742), (3.9, 2.35, 2.65, 736), (5.3, 5.6, 4.80, 684), (7.5, 6.1, 4.85, 684)])
def ecarte(t):
    k = lambda u: rampe(1.25+.35*u, 2.15+.45*u, t)
    def f(X, Z, u):
        q = k(u)*(1-rampe(4.35+.3*u, 5.2+.3*u, t)); m = 4*q*(1-q)
        if q <= 0: return X, Z, 0
        w = 3.1*math.sqrt(max(0, 1-((Z-8.6)/2.9)**2)) if 5.7 < Z < 11.5 else 0
        if Z < 7: w = max(w, 1.15+.10*Z)
        if w > 0 and abs(X) < w+.9: sg = 1 if X >= 0 else -1; X = mix(X, sg*(w+.9*(abs(X)/(w+.9))), q)
        return X, Z, m
    return f
VAL_P = lambda X, Z: min(1, max(.16, .12+.75*(abs(X)/3.4)**1.6+.10*max(0, 6-Z)*.4))
def tilt(t): return 1500*douce(7.45, 8.35, t)
P_V = [(0, .95, 8.05), (-.9, 1.0, 8.5), (-2.0, 1.7, 9.5), (-3.2, 3.6, 11.0), (-3.4, 6.0, 12.5), (-1.9, 8.2, 14.0), (.6, 8.7, 15.0), (3.0, 7.6, 15.6), (4.2, 5.8, 15.8), (3.4, 4.4, 15.7)]
def place14(t, cc=None):
    c = cc or cam14(t); c.hy += tilt(t); L = Lieu(c); bati(L); echafaud(L, t); L.libre(18, paves(c, VAL_P, zmax=17.5, tons=TP))
    poser_foule(L, t, ecarte(t) if 1.2 < t < 5.6 else None)
    if 1.0 < t < 5.6:                                                          # le carrosse traverse, s'arrête, repart : il roule de la longueur de ses tours de roue
        X = -9.5+9.5*MA.distance(t, 1.05, 2.75, 1, .1, .8)+11*max(0, 1-math.cos(min(PI/2, max(0, t-3.75)/1.5*PI/2))); m = 3.55/452; L.pose(X, ZC, m, lambda: berl(0, 0, 1, X/m/78))
    if 1.0 < t < 5.4:                                                          # lui : debout sur le marchepied, il descend, fait quelques pas
        u = MA.distance(t, 2.95, 3.75, 1, .25, .35); Z = mix(ZC-.55, ZL, u); X = -9.5+9.5*MA.distance(t, 1.05, 2.75, 1, .1, .8); Y = .55*(1-rampe(2.75, 2.98, t)); w = (1-Y/.55)
        L.pose(X, Z, M_LUI(1.92), debout(1, CREME, t, marche=rampe(2.95, 3.1, t)*(1-rampe(3.55, 3.8, t)), pw=PI*2.2*(t-2.95)), Y=Y, avant=.01)
        if w > 0: L.libre(Z+.02, quad(c, [(-.16, 0, Z), (.16, 0, Z), (.42, 0, Z-3.4*w), (-.42, 0, Z-3.4*w)], '#26090e', .85*w))
    s = ciel_p(c, t)+L.dessin()
    if t > 3.0:
        a = _f(3.0, 5.35, t); a = a*a*(3-2*a)*.4+a*.6; P = spline_m(P_V, c); s += fum(pousse(P, 0, max(.02, a)), 58, t, gr=1, tours=1.7, a=7, bouts=(.12, .05))
    if t > 6.1: s += lancer_m(t, c)
    return s
@lru_cache(8)
def _sp(P, n=150):
    p_ = np.array(P, float); q = np.r_[[2*p_[0]-p_[1]], p_, [2*p_[-1]-p_[-2]]]; o = []
    for i in range(1, len(q)-2):
        for h in np.linspace(0, 1, 16, endpoint=i == len(q)-3): o.append(.5*((2*q[i])+(-q[i-1]+q[i+1])*h+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*h*h+(-q[i-1]+3*q[i]-3*q[i+1]+q[i+2])*h**3))
    return np.array(o)
def spline_m(P, c, n=170):
    """Un voile posé dans le monde, vu par la caméra."""
    q = _sp(tuple(P)); q = q[q[:, 2] > c.z+.5]; return regulier(np.array([c(*v) for v in q]), n)
def _lance():
    r = random.Random(21); return [(r.uniform(-4.6, 4.6), r.uniform(10.5, 15.2), r.uniform(6.12, 7.2), r.uniform(5.2, 11.0), r.uniform(-.6, .6), r.uniform(-140, 140), r.uniform(3.5, 6), r.uniform(0, 6), i % 4) for i in range(52)]
LANCE = _lance()
def lancer_m(t, c):
    s = ''
    for i, (X, Z, t0, v, vx, vr, vb, b0, ty) in enumerate(sorted(LANCE, key=lambda q: -q[1])):
        u = t-t0; Y = 1.6+v*u-4.9*u*u
        if u < 0 or Y < 1.2: continue
        x, y = c(X+vx*u, Y, Z); s += chapeau(x, y, FOC*.0088/(Z-c.z), .4*vr*(u-.9), b0+vb*u*.6, (NN, NUI, '#3a0f14')[i % 3], (PEAU, CREME, RV)[i % 3], ty)
    return s
