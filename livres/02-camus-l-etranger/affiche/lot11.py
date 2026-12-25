"""Livre 2 · 16 à 19, au plus près du roman : l'autre est assis à l'ombre du rocher et n'avance jamais. C'est Meursault qui vient, puis qui fait encore quelques pas.
Sans se lever, l'homme montre un couteau ; le soleil s'y reflète et c'est cette lumière qui frappe Meursault.
PYTHONPATH=outils python3 …/lot11.py [instants…]"""
from lot10 import *
import lot10 as L10, large as G_, lot2 as L2
from affiche import _f
OUT = 'out/camus-lot11'
XA, YA, TIP = 850, 868, 210                                  # sa place, longueur de la lame


# ------------------------------------------------------------ Meursault : arrive, s'arrête, puis avance encore
P_A, N_A, D_A = .36, 5, 41.52
_d, _m = marche.Depart(D_A, P_A, 178, N_A+6), marche.Marche(D_A+(N_A-.6)*P_A, P_A, 178, N_A); _o, _j = _d.X[2]-_m.X[2], _d.T[2]
_M1 = G_.M1
class Avance:
    def __getattr__(s, n): return getattr(_M1, n)
    def bassin(s, t): return _M1.bassin(t) if t < D_A else _d.bassin(t) if t < _j else _o+_m.bassin(t)
    def corps(s, t): return _M1.corps(t) if t < D_A else _d.corps(t) if t < _j else _m.corps(t)
class Immobile:
    def __getattr__(s, n): return getattr(L2.M2, n)
    def bassin(s, t): return -(XA-806)/.30
    def corps(s, t): return None
AV = Avance()


# ------------------------------------------------------------ lui : assis par terre, adossé, genoux relevés
REFLET = (-1, 78)                                            # où le soleil se reflète, sur la lame
def couteau19(m, k, rot):
    """k : la lame sort du manche. Tenu droit devant lui."""
    h = max(1, TIP*k); q = p(f'M-22 -16V{-h*.60:.0f}Q-20 {-h*.90:.0f} 20 {-h:.0f}V-16Z', BL)+p(f'M4 -16V{-h*.84:.0f}L20 {-h:.0f}V-16Z', '#ffffff') if k > .03 else ''
    return g(f'translate({m[0]:.1f} {m[1]:.1f}) rotate({rot:.1f})', q+p('M-19 -18H19V56Q0 72 -19 56Z', JO)+carre(-36, -26, 72, 16, JF))


def main19(t): b = rampe(42.76, 42.98, t); return (mix(-154, -178, b), mix(-423, -500, b)), b
def assis17(t, c=PAP, lame=True):
    d = 19+7*rampe(42.35, 42.9, t)+.8*S(1.5*t); m, b = main19(t); F = []       # il se tasse contre le rocher quand l'autre approche
    for g_, a in (((-96, -152), (-160, -30)), ((-118, -166), (-206, -30))):
        F += [os2((0, -42), 42, g_, 35), os2(g_, 34, a, 26), Polygon([(a[0]+x, a[1]+y) for x, y in ((22, 30), (22, -14), (-22, -16), (-70, 14), (-74, 30))])]
    corps_ = clip('M-500 -900H500V-20H-500Z', g('translate(0 306)', homme(t=t, vide=c, mav=m, mar=(mix(-128, -110, b), -404), tete=-2)))
    kn = g('translate(0 306)', couteau19(m, rampe(42.80, 42.97, t), -d-6)) if lame and b > .02 else ''
    return p(lisse(F, 6), c)+g(f'rotate({d:.2f} 0 -40)', corps_+kn)


def sur_lame(t, gx, H):
    """Un point de la lame, dans le décor."""
    d = math.radians(19+7*rampe(42.35, 42.9, t)+.8*S(1.5*t)); (mx, my), _ = main19(t); r = math.radians(-math.degrees(d)-6); x, y = mx+gx*C(r)+H*S(r), my+306+gx*S(r)-H*C(r)+40
    return XA+.30*(x*C(d)-y*S(d)), YA+.30*(x*S(d)+y*C(d)-40)
def pointe(t):
    """La pointe de la lame, dans le décor."""
    d = math.radians(19+7*rampe(42.35, 42.9, t)+.8*S(1.5*t)); (mx, my), _ = main19(t); r = math.radians(-math.degrees(d)-6); x, y = mx+20*C(r)+TIP*S(r), my+306+20*S(r)-TIP*C(r); y += 40
    return XA+.30*(x*C(d)-y*S(d)), YA+.30*(x*S(d)+y*C(d)-40)


L2_M2 = L2.M2
G_.M1 = L2.M1 = AV; G_.M2 = Immobile(); G_.autre = assis17; G_.OMBRE_AUTRE = 0               # il est à l'ombre du rocher


# ------------------------------------------------------------ 18 et 19 d'un seul tenant
def vue19(t):
    """Échelle et placement de la caméra des plans 18-19 : d'un point du décor à l'écran."""
    c = douce(42.0, 43.0, t); Z = mix(1, 1.5, c); z = z17(t)
    return c, Z, lambda x, y: (mix(540, 540, c)+Z*(540+z*(x-540)-mix(540, 660, c)), mix(760, 700, c)+Z*(760+z*(y-760)-mix(760, 800, c)))
def plan1819(t, nu=False):
    """nu : sans le fond, pour le raccord 19 → 20."""
    s = '' if nu else G_.plage(t, seules=True) if t < 42.05 else fond(JA); z = z17(t); f = _f(41.50, 42.10, t); T = lambda q: g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', q)
    R = mix(214+32*_f(38.4, 41.7, t), 1500, f**2.2); bas = mix(420, 1700, _f(41.46, 41.92, t)**2)
    if f > 0 and not nu: s += T(clip(f'M-900 -1500H2100V{bas:.1f}H-900Z', el(470, 326, R, R, JA)))        # le soleil mange le ciel, la mer, le sable ; pas l'ombre
    lo = 1.06+.30*rampe(39.2, 41.7, t); x1 = 268+.30*AV.bassin(t); c1 = AV.corps(t); a = rampe(43.08, 43.26, t)
    if a > 0: c1 = (c1[0], c1[1], c1[2], (mix(c1[3][0], -62, a), mix(c1[3][1], -668, a)), mix(c1[4], 6, a), -7*a)
    moi = homme(t=t, allure=c1); q = g('translate(330 -34) scale(.72 .84)', rocher())+p('M752 822L1160 838V1024C960 1010 810 950 752 822Z', JF)
    e = _f(43.00, 43.11, t); ouv = 1.6+3.6*_f(43.08, 43.50, t); px, py = sur_lame(t, *REFLET); lum = ''
    if e > 0: an = math.atan2(900-.30*664-py, x1+10-px); L = 1600*e; w = math.radians(ouv); lum = p(f'M{px:.1f} {py:.1f}L{px+L*C(an-w):.1f} {py+L*S(an-w):.1f}L{px+L*C(an+w):.1f} {py+L*S(an+w):.1f}Z', '#ffffff')
    q += g(f'translate({x1:.1f} 900) scale(.30)', ombre(g('scale(-1 1)', homme(t=t, allure=c1, vide=INK)), -.52*lo, lo, INK))
    q += p('M1000 915C1030 820 1034 720 1066 640L1180 560L1330 600L1700 380L3000 520V960Z', INK)+p('M1066 640L1050 800L1120 880L1180 700L1180 560Z', BN)+p('M1000 915L3000 960V1300C2000 1250 1200 1120 1000 915Z', JF)
    q += lum+g(f'translate({XA} {YA}) scale(.30)', assis17(t))+g(f'translate({x1:.1f} 900) scale(-.30 .30)', moi)
    k = sort(42.96, 43.06, t)
    if k > 0: q += g(f'translate({px:.1f} {py:.1f}) rotate({26*_f(42.96, 43.80, t):.1f}) scale({.20*k:.3f})', p('M0 -210Q12 -12 150 0Q12 12 0 210Q-12 12 -150 0Q-12 -12 0 -210Z', '#ffffff'))
    s += T(q)
    c, Z, V = vue19(t); return g(f'translate({mix(540, 540, c):.1f} {mix(760, 700, c):.1f}) scale({Z:.4f}) translate({-mix(540, 660, c):.1f} {-mix(760, 800, c):.1f})', s)


def episode(t): return plan1819(t) if 41.45 <= t < 44.02 else L10.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
