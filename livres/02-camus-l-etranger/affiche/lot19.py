"""Livre 2 · 4 → 5 → 6. Le même chemin, les mêmes hommes. La tombe est au bord du chemin : le cortège y arrive, pose le cercueil à côté et l'ouvre.
Lui, le dernier, fait demi-tour et s'en va. On referme, chacun s'en va ; la caméra descend jusqu'au cercueil, la nuit tombe (6).
PYTHONPATH=outils python3 …/lot19.py [instants…]"""
from lot18 import *
import lot18 as L18, lot15 as L15, lot7 as L7, lot3 as L3
from affiche import _f
import tour
OUT = 'out/camus-lot19'
def lisse_(a, b, t): f = _f(a, b, t); return f*f*(3-2*f)


# ------------------------------------------------------------ le petit cimetière, au bord du chemin
FX, FY = 262, 672                                            # la fosse
FOSSE = [(FX, FY-14), (FX+104, FY-14), (FX+88, FY+22), (FX-16, FY+22)]
def croix_(c, o, h): return p('M0 0L-34 17L-29 21L6 3Z', o)+tr('M0 2V-38M-13 -25H13', c, 8)
def cypres_(c, o, h): return p('M0 0L-70 34L-58 42L8 8Z', o)+p(poly(lissage([(0, -120, 1), (15, -70), (17, -24), (0, 2, 1), (-17, -24), (-15, -70)], 8)), c)
def terre_(c, o, h):
    """La terre sortie de la fosse, la pelle plantée dedans."""
    return p(poly(lissage([(-60, 0, 1), (-34, -34), (0, -46), (40, -32), (60, 0, 1)], 8)), o)+p(poly(lissage([(-34, -4, 1), (-16, -32), (2, -43), (26, -26), (18, -3, 1)], 8)), c)+tr('M36 -30L48 -78M41 -80L55 -76', h, 5)
DECOR = [(croix_, x, y, k, CR) for x, y, k in ((60, 470, .9), (106, 456, .9), (152, 472, .95), (86, 508, 1), (136, 516, 1), (184, 512, 1))]+[(cypres_, x, y, k, BF) for x, y, k in ((22, 500, .85), (208, 446, .7))]+[(terre_, FX+52, FY-15, 1, JO)]
def cimetiere(): return p(poly(FOSSE), INK)+p(poly([FOSSE[0], FOSSE[1], (FX+100, FY-5), (FX-4, FY-5)]), '#5a3600')+''.join(g(f'translate({x} {y}) scale({k})', f(c, JF, INK)) for f, x, y, k, c in sorted(DECOR, key=lambda a: a[2]))


# ------------------------------------------------------------ la marche, puis l'arrivée
V0, H0, H1 = 42, 9.95, 10.75                                 # vitesse sur la route ; ils ralentissent, ils sont arrêtés
def dep(t):
    """Chemin parcouru depuis 7,6 s : régulier, puis il s'éteint en douceur."""
    if t <= H0: return V0*(t-7.6)
    D = H1-H0; u = min(1, (t-H0)/D); return V0*(H0-7.6)+V0*D*(u-u*u/2)
UC = L3._LG*.43+L15.RECUL_-96
def u_c(t): return UC-dep(t)
PC0 = L3.sur(u_c(20))                                        # le pied du cercueil, une fois posé
POSE_, OUV, FER = (10.72, 11.05), (11.32, 11.72), (12.02, 12.42)       # on le pose, on l'ouvre, on le referme
DT = (11.02, 11.62)                                          # son demi-tour
N_ = 13
BOUGE = (10.92, 11.50)
FINS = [(-68, 2), (-25, -19), (19, -21), (70, 2)]           # un pas chacun : deux aux bouts, deux restent derrière
RETRAIT = (12.22, 12.95)                                     # une fois refermé, chacun s'en va
PORT = [(-29, 8), (-29, -8), (27, -8), (27, 8)]
def lieu(i, t):
    if i < 0:
        x, y = L3.sur(UC+96+8*50+190-.93*dep(t)+52*max(0, t-DT[1]+.12)**1.15); return x, y
    if i >= 4: return L3.sur(UC+104+50*(i-4)-dep(t))
    x, y = L3.sur(u_c(t)+PORT[i][0]); y += PORT[i][1]; k = lisse_(*BOUGE, t); return mix(x, PC0[0]+FINS[i][0], k)-(70*max(0, t-12.34)**1.3 if i == 0 else 0), mix(y, PC0[1]+FINS[i][1], k)-(42*lisse_(*RETRAIT, t) if i in (1, 2) else 0) if i else mix(y, PC0[1]+FINS[0][1], k)
def taille(y): return .075+.052*y/1360
PAS_ = marche.Marche(80, .56, 214, 160); TAU = np.linspace(0, 40, 4001); BAS = np.array([PAS_.bassin(a) for a in TAU]); BAS = np.abs(BAS-BAS[0]); REPOS = PAS_.corps(90)
T0_, DT_ = 5.9, 1/60
@lru_cache(None)
def trajet(i):
    """Distance et vitesse, en unités du corps : le pas suit le chemin, le pied ne glisse pas."""
    T = np.arange(T0_, 13.8, DT_); P = np.array([lieu(i, t) for t in T]); d = np.hypot(*np.diff(P, axis=0).T); d = np.r_[d, d[-1:]]; v = d/np.array([taille(y) for y in P[:, 1]])/DT_; return T, np.cumsum(v*DT_), np.convolve(np.pad(v, 5, 'edge'), np.ones(11)/11, 'valid')
def melange(a, b, k): return mix(a, b, k) if not isinstance(a, (tuple, list)) else tuple(melange(x, y, k) for x, y in zip(a, b))
def allure(i, t):
    T, D, V = trajet(i); c = PAS_.corps(float(np.interp(np.interp(t, T, D)+137*(i % 5)+60*i, BAS, TAU))); k = 1-lisse_(30, 230, np.interp(t, T, V)); return melange(c, REPOS, k) if k > 0 else c
def silhouette(i, t, vide=None, om=False):
    c = allure(i, t)
    if i < 0:                                                 # il marche vers la droite, se retourne, repart vers la gauche
        k = _f(*DT, t); return g('scale(-1 1)', homme(t=t, allure=c, vide=vide)) if k <= 0 else homme(t=t, allure=c, vide=vide) if k >= 1 else tour.lui(t, k, c, (c[3], c[3]), (c[2], c[2]), vide)
    if i >= 4:
        x, _ = lieu(i, t); s = 1 if L3.sur(UC+104+50*(i-4)-dep(t)-4)[0] <= x else -1
        he = g(f'translate(0 {346-c[0]:.1f}) rotate({c[4]:.2f} 0 -340) rotate({c[5]:.2f} 10 -596) translate(0 -716)', p('M-74 0Q0 16 74 0L46 -14L40 -70Q0 -92 -40 -70L-46 -14Z', INK) if om else chapeau()); return g(f'scale({s} 1)', homme(t=t+i, allure=c, vide=vide)+he)
    inc = 12*lisse_(BOUGE[1]-.1, BOUGE[1]+.35, t)*(1-(lisse_(12.05, 12.35, t) if i == 0 else 0)); c = (*c[:4], c[4]-inc, c[5]-inc)
    if i in (0, 1):                                           # ces deux-là regardent vers la droite, une fois placés
        k = _f(BOUGE[0]+.10*i, BOUGE[1]+.10*i, t)-(_f(12.10, 12.44, t) if i == 0 else 0)
        if 0 < k < 1: return tour.lui(t+i, 1-k, c, (c[3], c[3]), (c[2], c[2]), vide)
        return g(f'scale({-1 if k >= 1 else 1} 1)', homme(t=t+i, allure=c, vide=vide))
    if i == 3:                                                # celui qui tient le couvercle
        a = lisse_(OUV[0]-.15, OUV[0]+.05, t)*(1-lisse_(FER[1]-.05, FER[1]+.25, t)); h = ouverture(t)/62; m = lambda q, dx: (mix(q[0], -96+dx, a), mix(q[1], mix(-330, -585, h), a)); c = (c[0], c[1], m(c[2], 24), m(c[3], 0), mix(c[4], -3, a), c[5])
    return homme(t=t+i, allure=c, vide=vide)
def pose19(i, t, X, Y, h, aplat=1): return g(f'translate({X:.1f} {Y:.1f}) scale({h:.4f})', ombre(silhouette(i, t, INK, True), -1.3, .55*aplat, INK)+silhouette(i, t, None if i < 0 else INK))


# ------------------------------------------------------------ le cercueil et son couvercle
HX0, HI0, EP0, EL0 = L15.HX0_, L15.HI0_, L15.EP0_, L15.EL0_
def forme(k): a, b = mix(.72, 1, k), mix(.60, 1, k); L7.HX, L7.HI, L7.EP, L7.EL = [(x*a, y) for x, y in HX0], [(x*a, y) for x, y in HI0], EP0*b, EL0*b
def ouverture(t): return 62*lisse_(*OUV, t)*(1-lisse_(*FER, t))
CAISSE = L7.caisse
class Leve(L7.Vue):
    """La même vue, mais tout ce qu'on dessine a tourné autour du bout de la caisse, côté tête."""
    def pt(v, x, y, z):
        c, s = C(v.lv), S(v.lv); a, b = 1010-y, z-L7.EP; return super().pt(x, 1010-a*c+b*s*0-b*s, L7.EP+a*s+b*c)
def cercueil(v, t):
    """Fermé : la caisse telle quelle. Ouvert : la caisse, son dedans clair, et le couvercle qui se lève."""
    a = ouverture(t)
    if a < .05: return CAISSE(v)
    el_, L7.EL = L7.EL, L7.EP+.01; hi, L7.HI = L7.HI, [(x*.9, 505+(y-505)*.965) for x, y in L7.HX]; s = CAISSE(v); q = v.face([(x, y, L7.EP) for x, y in reversed(L7.HI)]); s += p(L7.poly3(q), SAB) if q else ''; L7.EL, L7.HI = el_, hi
    w = Leve(90, 0, v.s, v.c, v.o, 90); w.__dict__.update(v.__dict__); w.lv = math.radians(a); n = 6; F = []
    B = [(x, y, L7.EP) for x, y in L7.HX]; T_ = [(x, y, L7.EL) for x, y in L7.HI]
    F.append((p, B, '#e0d2ad'))
    for i in range(n): F.append((p, [B[(i+1) % n], B[i], T_[i], T_[(i+1) % n]], '#443c42' if i in (1, 2, 3) else '#352e33'))
    F.append((p, T_[::-1], INK)); r = ''
    for _, P, c in F:
        Q = w.face(P); r += p(L7.poly3(Q), c) if Q else ''
    return s+r+tr('M%.1f %.1f' % w.pt(*B[0])+''.join('L%.1f %.1f' % w.pt(*b) for b in B[1:])+'Z', JO, 26*v.s)
def haut_c(t): return mix(33, 2, lisse_(*POSE_, t))
def boite(X, Y, ech, t):
    """Couché, vu de haut ; (X, Y) : le sol sous son milieu."""
    forme(0); v = L7.Vue(90, L15.POSE, ech, (0, 0, 0), (0, 0), 90); v = L7.Vue(90, L15.POSE, ech, v.monde(0, 505, 0), (X, Y-haut_c(t)*ech/L15.TAILLE), 90); s = cercueil(v, t); forme(1); return g(f'rotate({4*(1-lisse_(H0, POSE_[1], t)):.2f} {X:.1f} {Y:.1f})', s)
OMB = ((-48, -1), (44, 2), (6, 23), (-86, 20))               # l'ombre de la caisse au sol


# ------------------------------------------------------------ vu du ciel
ZC, C1, VERS = 1.72, (548, 752), (540, 650)
TC = (9.55, 11.5)
def vue5(t):
    """La caméra s'approche ; le lent grossissement du plan 4 se fond dedans."""
    e = L15.loupe(min(t, TC[0])); k = rampe(*TC, t); Z = e*zoom(1, ZC, k); w = (1-e/Z)/(1-1/ZC) if Z > e else 0; o = (540+(C1[0]-540)*e, 640+(C1[1]-640)*e); return mix(o[0], VERS[0], w), mix(o[1], VERS[1], w), Z
def monde(t):
    R = [(lieu(i, t)[1], i, pose19(i, t, *lieu(i, t), taille(lieu(i, t)[1]))) for i in range(-1, N_)]; x, y = L3.sur(u_c(t)); q = lisse_(*POSE_, t)
    s = p(poly([(x+a*mix(.8, 1, q), y+mix(10, 0, q)+b) for a, b in OMB]), INK, op=.8*q+.0) if q > 0 else ''
    return ''.join(a for _, _, a in sorted(R) if _ <= y+.5)+s+boite(x, y, L15.TAILLE, t)+''.join(a for _, _, a in sorted(R) if _ > y+.5)
def chemin(t):
    X, Y, Z = vue5(t); return fond(JA)+g(f'translate({X:.2f} {Y:.2f}) scale({Z:.5f}) translate({-C1[0]} {-C1[1]})', L3.pays(t, 1)+cimetiere()+monde(t))
L18.chemin = chemin


# ------------------------------------------------------------ 5 → 6 : la caméra descend jusqu'au cercueil, la nuit tombe
TN = (11.98, 13.36)
VF = L7.VF; CF = VF.pt(0, 505, 0); ZF_ = ZC*L15.loupe(TC[0]); CIB = (VERS[0]+(PC0[0]-C1[0])*ZF_, VERS[1]+(PC0[1]-C1[1])*ZF_)
def vue6(t):
    a = L15.TAILLE*ZF_; ech = zoom(a, L7.CAM_S, rampe(TN[0], 13.06, t)); q = rampe(12.72, TN[1], t); forme(rampe(*TN, t)); g0, g1 = CIB[0]-505*a, CF[0]-505*L7.CAM_S
    X = mix(mix(g0, 460, rampe(TN[0], 12.80, t)), g1, q)+505*ech; Y = mix(CIB[1]-2*ZF_, CF[1], rampe(TN[0], 12.98, t)); he = mix(L15.POSE, .8, rampe(TN[0], 13.02, t)); u = (0, 0, mix(-505, -964, q)); v = L7.Vue(90, he, ech, u, (0, 0), 90); m, n = v.pt(0, 505, 0); return L7.Vue(90, he, ech, u, (X-m, Y-n), 90)
class Sol6:
    """Le sol du plan 4, de plus en plus rasant, autour du pied du cercueil."""
    def __init__(s, t):
        v = vue6(t); s.Z = v.s/L15.TAILLE; s.P = .046*rampe(TN[0], 13.02, t)**2.2; s.q = S(v.e)/S(math.radians(L15.POSE)); a, b = v.pt(0, 505, 0); s.ox, s.oy = a, b+2*ZF_*(1-rampe(*TN, t)); n = rampe(12.75, TN[1], t)
        s.hor = s.oy-s.Z*s.q/s.P if s.P > 1e-7 else -1e7
        if s.hor > -3000: s.hor = mix(s.hor, 1132, n); s.q = (s.oy-s.hor)*s.P/s.Z
    def __call__(s, x, y):
        w = 1-s.P*(y-PC0[1]); return (0, 0, 0) if w < .12 else (s.ox+s.Z*(x-PC0[0])/w, s.oy+s.Z*s.q*(y-PC0[1])/w, s.Z/w)
    def forme(s, G, c):
        lim = PC0[1]+(.86/s.P if s.P > 1e-6 else 9e3); G = G.intersection(box(-4e3, -4e3, 6e3, min(9e3, lim))); d = ''
        for H in getattr(G, 'geoms', [G]):
            if H.is_empty or H.geom_type != 'Polygon': continue
            for a in (H.exterior, *H.interiors): d += poly([s(*q)[:2] for q in a.segmentize(30).coords])
        return f'<path d="{d}" fill="{c}" fill-rule="evenodd"/>' if d else ''
NOIR6 = '#07111f'
def sombre(c, n): return teinte(teinte(c, '#7d4a12', min(1, 2*n)), NOIR6, max(0, 2*n-1))
CIEL7 = L7.ciel
def paysage6(t):
    A = Sol6(t); n = rampe(12.2, 13.1, t); s = g(f'translate(0 {A.hor-1132:.1f})', CIEL7(t, 1)) if A.hor > -60 else ''; s += carre(-60, max(-60, A.hor), 1220, 3000, sombre(JA, n)); F, T = L15.pays_formes()
    if n < 1:
        s += ''.join(A.forme(P, sombre(c, n)) for P, c in F)+A.forme(Poly_(FOSSE), teinte(INK, NOIR6, n))
        for i, x, y, k in sorted(T, key=lambda a: a[2]):
            X, Y, e = A(x, y); a = k*e
            if e > 0 and -200*e < X < 1080+200*e and Y-60*a < 1400: s += p(poly([(X, Y), (X-70*a, Y+34*a*A.q), (X-52*a, Y+44*a*A.q), (X+10*a, Y+9*a*A.q)]), sombre(JF, n))+el(X+1.5*S(2*t+i)*e, Y-16*a, 21*a, 25*a, teinte(BF, NOIR6, n))
        for f, x, y, k, c in sorted(DECOR, key=lambda a: a[2]):
            X, Y, e = A(x, y)
            if e > 0 and -300*e < X < 1080+300*e and Y-150*e < 1400: s += g(f'translate({X:.1f} {Y:.1f}) scale({k*e:.4f})', f(teinte(c, NOIR6, n), sombre(JF, n), teinte(INK, NOIR6, n)))
        s += A.forme(Poly_([(PC0[0]+a, PC0[1]+b) for a, b in OMB]), teinte(teinte(sombre(CR, n), INK, .8), sombre(JA, n), rampe(12.35, 12.95, t)))
    R = []
    for i in range(-1, N_):
        x, y = lieu(i, t); X, Y, e = A(x, y); h = taille(y)*e
        if e <= 0 or X+500*h < 0 or X-500*h > 1080 or t > 13.2: continue
        R.append((y, i, pose19(i, t, X, Y, h, A.q)))
    R.sort(); return s+''.join(q for y, _, q in R if y <= PC0[1]+.5), ''.join(q for y, _, q in R if y > PC0[1]+.5)
def plan56(t):
    """Le plan 6 de lot7, avec notre caméra, notre sol et notre nuit jusqu'à 13,36 s ; ensuite rien ne change."""
    fonds, devant = paysage6(t) if t < TN[1] else ('', ''); N = ('vue56', 'ciel', 'FOND5', 'OMBRE5', 'LUI5', 'amorti', 'caisse'); G = [getattr(L7, n) for n in N]; rien = lambda *a: ''
    try:
        if t >= TN[1]: forme(1)
        for n, f in zip(N, (lambda t: (vue6(t), .9999), lambda t, u: CIEL7(t, 1) if t >= TN[1] else '', lambda t, u: fonds, rien, rien, lambda *a: 0, lambda v: cercueil(v, t))): setattr(L7, n, f)
        return L7.plan58(t)+devant
    finally:
        for n, f in zip(N, G): setattr(L7, n, f)
        forme(1)


def episode(t):
    if L18.TZ[0] <= t < L18.TB[1]: return L18.plan23(t)
    if L18.TB[1] <= t < TN[0]: return chemin(t)
    if TN[0] <= t < 14.2: return plan56(t)
    forme(1); return L18.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
