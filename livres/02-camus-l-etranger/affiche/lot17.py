"""Livre 2 · 3 à 6, d'un seul tenant. Le télégramme qu'il tient devient la feuille posée sur le livre ; elle se tourne sur la première phrase, et la ligne d'en dessous est le cortège.
Le sable recouvre le livre : le blanc de la page devient la route (4). Le cortège entre dans le virage et fait cercle autour du cercueil ; lui, le dernier, fait demi-tour (5).
La caméra passe par la place qu'il a laissée et descend jusqu'au cercueil ; la nuit tombe (6). Les mêmes hommes, du début à la fin.
PYTHONPATH=outils python3 …/lot17.py [instants…]"""
from lot16 import *
import lot16 as L16, lot15 as L15, lot7 as L7, lot3 as L3, lot1 as L1
from affiche import _f
import pilotes, tour, cv2
from shapely.geometry import Point, box
from shapely.geometry.polygon import orient
from shapely.affinity import rotate as tourne_, affine_transform as affine_
OUT = 'out/camus-lot17'
PX, PY, PK = L3.PX, L3.PY, L3.PK
def chem(P): return ''.join(''.join(poly(list(r.coords)) for r in (orient(G).exterior, *orient(G).interiors)) for G in getattr(P, 'geoms', [P]) if G.geom_type == 'Polygon' and not G.is_empty)
def texte(x, y, s, taille, c, anc='start'): return f'<text x="{x}" y="{y}" font-family="Liberation Serif" font-size="{taille}" text-anchor="{anc}" fill="{c}">{s}</text>'


# ------------------------------------------------------------ le cortège : chacun a sa place dans la file, puis dans le cercle
CC = (655, 790)                                              # le milieu du cercle, dans le repère du plan 4
RX, RY = 142, 92
TG, TP, TD = 9.10, 10.90, 11.80                              # ils quittent la file ; le cercueil est posé ; tous sont en place
UC = 1474                                                    # le cercueil sur la route, quand ils quittent la file
VIT = 40
def u_c(t): return UC-VIT*(t-TG)
def lisse_(a, b, t): f = _f(a, b, t); return f*f*(3-2*f)
def cercueil_p(t):
    """Le pied du cercueil sur le sol."""
    a, b = L3.sur(u_c(min(t, TG+.9))); k = lisse_(TG, TP, t); return mix(a, CC[0], k), mix(b, CC[1]+8, k)
ANG = [math.radians(134+272*i/12) for i in range(13)]        # une ouverture devant : sa place à lui
PLACES = [(CC[0]+RX*C(a), CC[1]+30+RY*S(a)) for a in ANG]
N_ = 13                                                      # 0 à 3 : ceux qui portent ; 4 à 12 : la file
PORT = [(-24, -8), (24, -8), (-24, 8), (24, 8)]
def file_(i, t): return L3.sur(u_c(t)+92+41*(i-4))
def _affecte():
    from scipy.optimize import linear_sum_assignment
    D0 = [(CC[0]+a, CC[1]+8+b) for a, b in PORT]+[file_(i, TG+.5) for i in range(4, N_)]
    M = np.array([[math.dist(a, b)**2*(2.6 if i < 4 else 1) for b in PLACES] for i, a in enumerate(D0)]); return dict(zip(*[list(map(int, q)) for q in linear_sum_assignment(M)]))
QUI = _affecte()
def lieu(i, t):
    if i < 4: x, y = cercueil_p(t); k = lisse_(TP+.02, TD, t); a = (x+PORT[i][0], y+PORT[i][1])
    else: a = file_(i, min(t, TG+1.2)); k = lisse_(TG+.05*(i-4), TG+2.0+.06*(i-4), t)
    b = PLACES[QUI[i]]; return mix(a[0], b[0], k), mix(a[1], b[1], k)
# lui : il traîne derrière, ralentit, fait demi-tour et repart
DT = (10.72, 11.40)
def u_l(t): return 2272+VIT*(max(0, DT[0]-t)-.10*0)+46*max(0, t-DT[1])**1.12
def lieu_l(t): return L3.sur(u_l(t))
def taille(y): return .075+.052*y/1360
PAS_ = marche.Marche(80, .56, 214, 160)
T0_, DT_ = 4.2, 1/60
@lru_cache(None)
def trajet(i):
    """Distance parcourue et vitesse, en unités du corps : le pas suit le chemin, le pied ne glisse pas."""
    T = np.arange(T0_, 13.6, DT_); P = np.array([(lieu_l(t) if i < 0 else lieu(i, t)) for t in T]); d = np.hypot(*np.diff(P, axis=0).T); d = np.r_[d, d[-1:]]; h = np.array([taille(y) for y in P[:, 1]]); v = d/h/DT_
    v = np.convolve(np.pad(v, 6, 'edge'), np.ones(13)/13, 'valid'); return T, np.cumsum(v*DT_), v, P
TAU = np.linspace(0, 40, 4001); BAS = np.array([PAS_.bassin(a) for a in TAU]); BAS = np.abs(BAS-BAS[0])
REPOS = PAS_.corps(90)
def melange(a, b, k): return mix(a, b, k) if not isinstance(a, (tuple, list)) else tuple(melange(x, y, k) for x, y in zip(a, b))
def allure(i, t):
    T, D, V, _ = trajet(i); d, v = np.interp(t, T, D), np.interp(t, T, V); c = PAS_.corps(float(np.interp(d+137*(i % 5), BAS, TAU))); k = 1-lisse_(40, 260, v); return melange(c, REPOS, k) if k > 0 else c
@lru_cache(None)
def sens_(i):
    """Où il regarde : 1 à gauche, -1 à droite ; le chemin, puis le cercueil. Rend les demi-tours (instant, avant, après)."""
    T, _, V, P = trajet(i); a = -1 if i < 0 else 1; fin = 1 if i < 0 or P[-1][0] > CC[0] else -1; R = []
    if i < 0: return a, [(DT[0]+.02, DT[1]+.02, 1)]
    s = 1 if P[60][0] > P[150][0] else -1; n = int((TG-.4-T0_)/DT_); s0 = 1 if P[5][0] > P[45][0] else -1; cour = s0
    for j in range(20, len(T)-20, 6):
        dx = P[min(len(T)-1, j+14)][0]-P[j-14][0]; q = (-1 if dx > 0 else 1) if abs(dx) > 5 else cour
        if t_fin(i) < T[j]: q = fin
        if q != cour and (not R or T[j]-R[-1][1] > .15): R.append((T[j]-.2, T[j]+.25, q)); cour = q
    return s0, R
def t_fin(i): return TD-.25 if i < 4 else TG+1.75+.06*(i-4)
def regard(i, t):
    s0, R = sens_(i); s = s0
    for a, b, q in R:
        if t >= b: s = q
        elif t > a: return s, _f(a, b, t), q
    return s, 0, s
def incline(i, t): return 0 if i < 0 else 13*lisse_(t_fin(i), t_fin(i)+.45, t)
def silhouette(i, t, vide=None, ombre_=False):
    c = allure(i, t); s, k, q = regard(i, t); inc = incline(i, t); chap = i >= 4
    if 0 < k: f = tour.lui(t+i, k if s < 0 else 1-k, c, (c[3], c[3]), (c[2], c[2]), vide); ch = 0
    else: f = homme(t=t+i, allure=(c[0], c[1], c[2], c[3], c[4]-inc, c[5]-inc), vide=vide)
    if chap and vide == INK and ombre_: f += g(f'translate(0 {346-c[0]:.1f}) rotate({(c[4]-inc) if not k else 0:.2f} 0 -340) translate(0 -716)', p('M-74 0Q0 16 74 0L46 -14L40 -70Q0 -92 -40 -70L-46 -14Z', INK))
    elif chap:
        he = g(f'translate(0 {346-c[0]:.1f}) rotate({(c[4]-inc) if not k else 0:.2f} 0 -340) rotate({(c[5]-inc) if not k else 0:.2f} 10 -596) translate(0 -716)', chapeau()); f = f+he
    return f if k else g(f'scale({s} 1)', f)
def pose17(i, t, X, Y, h, om=INK, aplat=1):
    """La silhouette et son ombre, à l'échelle h."""
    return g(f'translate({X:.1f} {Y:.1f}) scale({h:.4f})', ombre(silhouette(i, t, om, True), -1.3, .55*aplat, om)+silhouette(i, t, None if i < 0 else INK))


# ------------------------------------------------------------ le cercueil, porté puis posé
HX0, HI0, EP0, EL0 = L15.HX0_, L15.HI0_, L15.EP0_, L15.EL0_
def forme(k): a, b = mix(.72, 1, k), mix(.60, 1, k); L7.HX, L7.HI, L7.EP, L7.EL = [(x*a, y) for x, y in HX0], [(x*a, y) for x, y in HI0], EP0*b, EL0*b
def boite(X, Y, ech, haut=33, rot=0):
    """Couché, vu de haut ; (X, Y) : le sol sous son milieu."""
    forme(0); v = L7.Vue(90, L15.POSE, ech, (0, 0, 0), (0, 0), 90); v = L7.Vue(90, L15.POSE, ech, v.monde(0, 505, 0), (X, Y-haut*ech/L15.TAILLE), 90); s = L7.caisse(v); forme(1); return g(f'rotate({rot:.2f} {X:.1f} {Y:.1f})', s)
def haut_c(t): return mix(33, 3, lisse_(TP-.10, TP+.25, t))


# ------------------------------------------------------------ les gens et la caisse, sur un sol donné
class Aerien:
    """Le dessin vu du ciel, tel quel."""
    q = 1
    def __call__(s, x, y): return x, y, 1
def monde(t, A, avant=None):
    """Tout ce qui est posé sur le sol, du fond vers nous."""
    R = []
    for i in range(-1, N_):
        x, y = lieu_l(t) if i < 0 else lieu(i, t); X, Y, e = A(x, y)
        if e <= 0: continue
        h = taille(y)*e
        if X+900*h < 0 or X-400*h > 1080 or Y-800*h > 1380: continue
        R.append((y-(0 if i >= 4 or i < 0 else 0), pose17(i, t, X, Y, h, aplat=A.q)))
    if avant is None:
        x, y = cercueil_p(t); X, Y, e = A(x, y); k = 1-lisse_(TG, TP, t); R.append((y+.1, p(poly([(X-48, Y-2), (X+44, Y+2), (X+4, Y+24), (X-88, Y+20)]), JF, op=.9)+boite(X, Y, L15.TAILLE*e, haut_c(t), 4*k)))
    return ''.join(q for _, q in sorted(R, key=lambda a: a[0]))


# ------------------------------------------------------------ 2 → 3 : le télégramme posé sur le livre
INCL = -2.5; R_ = f'rotate({INCL} 540 680)'
PG = (92, 60, 960, 60+868*136/108); KS = 868/108; PC = ((PG[0]+PG[2])/2, (PG[1]+PG[3])/2)
_a = math.radians(INCL); PCE = (540+(PC[0]-540)*C(_a)-(PC[1]-680)*S(_a), 680+(PC[0]-540)*S(_a)+(PC[1]-680)*C(_a))
TZ = (3.86, 4.50)
def cam23(t):
    k = douce(*TZ, t); z = 1+.02*max(0, t-2.6); x, y = 700+(PX-148*PK-700)*z, 560+(PY-504*PK-560)*z; Z = zoom(1, KS/(PK*z), k); w = (1-1/Z)/(1-PK*z/KS)
    c = f'translate({mix(540, PCE[0], w):.2f} {mix(640, PCE[1], w):.2f}) rotate({(9+INCL)*rampe(0, 1, k):.3f}) scale({Z:.5f}) translate({-mix(540, x, w):.3f} {-mix(640, y, w):.3f})'; return c, c+f' translate(700 560) scale({z:.5f}) translate(-700 -560) translate({PX} {PY}) scale({PK})'
def livre(t):
    """Le livre ouvert, vu du ciel ; la page de droite est blanche, avec la phrase."""
    x0, y0, x1, y1 = PG; r = random.Random(3); s = p(f'M-1300 {y0+70}H{x1+40}L{x1+130} {y1+170}H-1300Z', JF)
    s += ''.join(p(f'M-1300 {y0+40-6*i}H{x1+40-6*i}V{y1+40-6*i}H-1300Z', c) for i, c in enumerate(('#154a86', '#154a86', SAB, CR, SAB, CR, SAB)))+p(f'M-1300 {y0}H{x1}V{y1}H-1300Z', CR)
    # la phrase tient entre deux bras de la future route : le sable la recouvre d'un coup d'œil, la route ne passe pas dessus
    return s+(texte(PC[0], y0+112, 'I', 52, INK, 'middle')+texte(350, 424, 'Aujourd’hui,', 80, INK)+texte(350, 520, 'maman est morte.', 80, INK) if t >= TZ[1] else '')
def reliure(t):
    """La page de gauche, puis le dos de la feuille qui s'est posé dessus."""
    x0, y0, x1, y1 = PG; r = random.Random(3)
    return p(f'M-1300 {y0}H{x0}V{y1}H-1300Z', '#efe3c2')+''.join(carre(-900, y0+80+46*i, 940-(0 if r.random() < .8 else 70), 7, '#b9a983') for i in range(21) if t < TF[1])+pli_()
def pli_():
    x0, y0, x1, y1 = PG; m = (y0+y1)/2; return p(f'M{x0} {y0}Q{x0+44} {m} {x0} {y1}H{x0-22}Q{x0+8} {m} {x0-22} {y0}Z', '#cdbb8e')+p(f'M{x0} {y0}Q{x0+84} {m} {x0} {y1}Q{x0+44} {m} {x0} {y0}Z', '#e6d8b2')
TF = (4.70, 5.36)                                            # la feuille se tourne
def feuille(t):
    a = math.pi*lisse_(*TF, t); c, s_ = C(a), S(a); x0, y0, x1, y1 = PG; w = x1-x0; m = lambda q: g(f'matrix({c:.5f} {-.16*s_:.5f} 0 1 {x0} 0)', q)
    if a >= math.pi: return ''
    om = clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', p(f'M{x0} {y0}H{x0+max(0, w*c)+190*s_:.1f}V{y1}H{x0}Z', '#e0d2ad')) if a > 0 else ''
    if c > 0: return om+m(g(f'translate({w/2} {PC[1]:.2f}) scale({KS:.5f})', pilotes.telegramme()))
    return om+m(p(f'M0 {y0}H{w}V{y1}H0Z', teinte('#efe3c2', '#cdbb8e', .6*s_)))+pli_()
def bras23(t):
    """Sa main lâche la feuille et sort du cadre."""
    kw = dict(t=t, mar=(16, -346), mav=L3.MAIN, tete=-9+2*S(1.7*t), main_av=False); o = 1500*rampe(TZ[1], 5.02, t); return o, homme(**kw), L3.PINCE
def plan23(t):
    """Fin du plan 2, et le livre sous la feuille."""
    c, cc = cam23(t); s = g(c, L3.plan12(t)) if t < TZ[1]+.5 else fond(JA); dx = -1500*(1-rampe(3.96, TZ[1], t)); o, h, pi_ = bras23(t); bal = 1.6*S(2.1*t)*(1-rampe(3.7, 4.35, t))
    if t >= TZ[1]: s = fond(JA)+g(R_, grains(-60, 1140, -20, 1400, 70, 21, JO))
    if t > 3.96: s += g(R_, g(f'translate({dx:.1f} 0)', livre(t)+reliure(t)))
    if t < 5.03: s += g(f'translate({o:.1f} {o*.25:.1f})', g(cc, h))
    if t < TZ[1]: s += g(cc+f' translate(-148 {-504+bal:.2f}) rotate({-9+1.2*S(3.1*t)*(1-rampe(3.7, 4.35, t)):.3f})', pilotes.telegramme())
    if t < 5.03: s += '' if t >= TZ[1] else g(cc, g(f'translate(0 {bal:.2f})', pi_))
    return s, (g(f'translate({o:.1f} {o*.25:.1f})', g(cc, pi_)) if TZ[1] <= t < 5.03 else '')


# ------------------------------------------------------------ 3 → 4 : le sable recouvre le livre, le blanc de la page reste : c'est la route
ROUTE = L15.pays_formes()[0][-1][0]
PAGE = tourne_(box(PG[0], PG[1], PG[2], PG[3]), INCL, origin=(540, 680))
CADRE = box(-400, -400, 1500, 1800)
TS = (6.95, 8.45)
def tombe(): x, y = L3.sur(L3._LG*.13); return carre(x-34, y-66, 74, 26, INK)
def plan34(t):
    k = rampe(*TS, t); s, devant = plan23(t)
    if t >= TF[1]: s = fond(JA)+g(R_, grains(-60, 1140, -20, 1400, 70, 21, JO)+livre(t)+reliure(t))
    if k > 0:
        b = 640*(1-k)**1.35; E = ROUTE.buffer(b, 12) if b > .5 else ROUTE; d = 900*_f(0, .8, k)**1.4
        s += p(chem(ROUTE.intersection(PAGE.buffer(d)).difference(PAGE)), CR); s += clip(chem(CADRE.difference(E)), L3.pays(t, 1)+tombe())
    s += '' if t < TZ[1] else monde(t, Aerien()) if t > TF[1]+.1 else clip(chem(PAGE), monde(t, Aerien())); return s+(g(R_, feuille(t)) if TZ[1] <= t < TF[1] else '')+devant


# ------------------------------------------------------------ 4 → 5 : la caméra s'approche, le virage devient une place, ils font cercle
ZC = 1.72; CIBLE = (540, 590)
def vue5(t):
    e = L15.loupe(min(t, TG)); k = rampe(TG, TN[0], t); Z = e*zoom(1, ZC, k); w = (1-e/Z)/(1-1/ZC) if Z > e else 0; o = (540+(CC[0]-540)*e, 640+(CC[1]-640)*e); X, Y = mix(o[0], CIBLE[0], w), mix(o[1], CIBLE[1], w); return X, Y, Z
PLACE = unary_union([affine_(Point(0, 0).buffer(1, 48), [258, 0, 0, 168, CC[0]-12, CC[1]+4]), ROUTE.intersection(box(560, 560, 1000, 1040))]).convex_hull
@lru_cache(None)
def place(t):
    """Le blanc de la route gagne l'intérieur du virage."""
    k = lisse_(TG+.1, 11.35, t)
    if k <= 0: return ROUTE
    if k >= 1: return ROUTE.union(PLACE).buffer(36).buffer(-36)
    return ROUTE.union(PLACE.intersection(ROUTE.buffer(190*k)).buffer(-18*min(1, 6*k)).buffer(18*min(1, 6*k))).buffer(36*k).buffer(-36*k)
def plan45(t):
    X, Y, Z = vue5(t); s = L3.pays(t, 1)+tombe()+(p(chem(place(t)), CR) if t > TG+.1 else '')+monde(t, Aerien())
    return fond(JA)+g(f'translate({X:.2f} {Y:.2f}) scale({Z:.5f}) translate({-CC[0]} {-CC[1]})', s)


# ------------------------------------------------------------ 5 → 6 : par la place qu'il a laissée, jusqu'au cercueil ; la nuit tombe
TN = (11.66, 13.36)
VF = L7.VF; CF = VF.pt(0, 505, 0)                            # le milieu du cercueil au plan 6
def vue6(t):
    k = rampe(*TN, t); a = L15.TAILLE*ZC; ech = zoom(a, L7.CAM_S, rampe(TN[0], 13.04, t)); q = rampe(12.70, TN[1], t); forme(k); v = L7.Vue(90, 0, 1, (0, 0, 0), (0, 0), 90)
    long_ = 505*ech; g0 = CIBLE[0]-505*a; g1 = CF[0]-505*L7.CAM_S; gauche = mix(mix(g0, 470, rampe(TN[0], 12.75, t)), g1, q)              # la caméra glisse le long de la caisse
    X = gauche+long_; Y0 = CIBLE[1]+8*ZC-3*ZC; Y = mix(Y0, CF[1], rampe(TN[0], 12.95, t)); he = mix(L15.POSE, .8, rampe(TN[0], 13.0, t)); u = (0, 0, mix(-505, -964, q)); v = L7.Vue(90, he, ech, u, (0, 0), 90); a, b = v.pt(0, 505, 0); return L7.Vue(90, he, ech, u, (X-a, Y-b), 90)
class Sol6:
    def __init__(s, t):
        v = vue6(t); s.v = v; s.Z = v.s/L15.TAILLE; s.P = .034*rampe(TN[0], 13.0, t)**2.4; s.q = S(v.e)/S(math.radians(L15.POSE)); a, b = v.pt(0, 505, 0); s.ox, s.oy = a, b+3*ZC*(1-rampe(*TN, t))
        n = rampe(12.75, TN[1], t); s.hor = s.oy-s.Z*s.q/s.P if s.P > 1e-7 else -1e7; s.hor = mix(s.hor, 1132, n) if s.hor > -3000 else s.hor
        if s.hor > -3000: s.q = (s.oy-s.hor)*s.P/s.Z
    def __call__(s, x, y):
        w = 1-s.P*(y-CC[1]-8); 
        if w < .12: return 0, 0, 0
        return s.ox+s.Z*(x-CC[0])/w, s.oy+s.Z*s.q*(y-CC[1]-8)/w, s.Z/w
    def forme(s, G, c):
        lim = CC[1]+8+(.86/s.P if s.P > 1e-6 else 9e3); G = G.intersection(box(-4e3, -4e3, 6e3, min(9e3, lim))); d = ''
        for H in getattr(G, 'geoms', [G]):
            if H.is_empty or H.geom_type != 'Polygon': continue
            for a in (H.exterior, *H.interiors): d += poly([s(*q)[:2] for q in a.segmentize(30).coords])
        return f'<path d="{d}" fill="{c}" fill-rule="evenodd"/>' if d else ''
NOIR6 = '#07111f'
def nuit6(t): return rampe(12.0, 13.1, t)
def sombre(c, n): return teinte(teinte(c, '#7d4a12', min(1, 2*n)), NOIR6, max(0, 2*n-1))
def paysage6(t):
    A = Sol6(t); n = nuit6(t); s = ''
    if A.hor > -60: s += g(f'translate(0 {A.hor-1132:.1f})', CIEL7(t, 1))
    y = max(-60, A.hor); s += carre(-60, y, 1220, 3000, sombre(JA, n)); F, T = L15.pays_formes()
    corps_ = ''.join(A.forme(P, sombre(c, n)) for P, c in F[:-1])+A.forme(place(t), sombre(CR, n))
    for i, x, yy, k in sorted(T, key=lambda a: a[2]):
        X, Y, e = A(x, yy)
        if e > 0 and -200*e < X < 1080+200*e and Y-60*k*e < 1400: a = k*e; corps_ += p(poly([(X, Y), (X-70*a, Y+34*a*A.q), (X-52*a, Y+44*a*A.q), (X+10*a, Y+9*a*A.q)]), sombre(JF, n))+el(X+1.5*S(2*t+i)*e, Y-16*a, 21*a, 25*a, teinte(BF, NOIR6, n))
    s += corps_ if n < 1 else ''
    x, yy = cercueil_p(t); Q = [A(x+a, yy+b) for a, b in ((-48, -2), (44, 2), (4, 24), (-88, 20))]
    if n < 1 and min(q[2] for q in Q) > 0: s += p(poly([q[:2] for q in Q]), sombre(JF, n), op=.9)
    R = []
    for i in range(-1, N_):
        x, yy = lieu_l(t) if i < 0 else lieu(i, t); X, Y, e = A(x, yy); h = taille(yy)*e
        if e <= 0 or X+500*h < 0 or X-500*h > 1080 or t > 13.10: continue
        R.append((yy, i, pose17(i, t, X, Y, h, INK, A.q)))
    R.sort(key=lambda a: a[0]); s += ''.join(q for y_, i, q in R if y_ <= CC[1]+8); return s, ''.join(q for y_, i, q in R if y_ > CC[1]+8)
CIEL7 = L7.ciel; _ici = {}
def plan56(t):
    """Le plan 6 de lot7, avec notre caméra, notre sol et notre nuit jusqu'à 13,36 s ; ensuite rien ne change."""
    fonds, devant = paysage6(t) if t < TN[1] else ('', ''); G = L7.vue56, L7.ciel, L7.FOND5, L7.OMBRE5, L7.LUI5, L7.amorti
    try:
        L7.vue56 = lambda t: (vue6(t), .9999); L7.ciel = lambda t, u: CIEL7(t, 1) if t >= TN[1] else ''; L7.FOND5 = lambda t, u: fonds; L7.OMBRE5 = L7.LUI5 = lambda *a: ''; L7.amorti = lambda *a: 0
        if t >= TN[1]: forme(1)
        return L7.plan58(t)+devant
    finally: L7.vue56, L7.ciel, L7.FOND5, L7.OMBRE5, L7.LUI5, L7.amorti = G; forme(1)


def episode(t):
    if TZ[0] <= t < 8.60: return plan34(t)
    if 8.60 <= t < TN[0]: return plan45(t)
    if TN[0] <= t < 14.2: return plan56(t)
    forme(1); return L16.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
