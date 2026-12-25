"""Livre 2 · 19 à 21, sans quitter la scène : tout est jaune, Meursault tire, l'homme tombe, chaque balle troue le jaune au-dessus d'eux.
Puis on recule : ce jaune était le soleil, il se retire et laisse la plage. PYTHONPATH=outils python3 …/lot16.py [instants…]"""
from lot15 import *
import lot15 as L15, lot11 as L11, large as G_, lot2 as L2, lot3 as L3
from affiche import _f
OUT = 'out/camus-lot16'
A20, REC = 43.24, (46.46, 47.56)                             # la scène descend un peu, pour laisser la place au ciel ; le recul
BAS, TIRS_ = 300, G_.TIRS
BR = '#4a2f00'


# ------------------------------------------------------------ lui, l'homme sans nom : assis, puis couché ; jamais debout
def tombe(t): u = _f(TIRS_[0]+.02, TIRS_[0]+.40, t); return u**1.25
def homme20(t, u, c=PAP):
    """u : 0 assis contre le rocher, 1 couché sur le dos, un genou plié."""
    if u <= 0: return L11.assis17(t, c, False)
    re = amorti(t-TIRS_[0]-.40, 3, 9, 26) if t > TIRS_[0]+.40 else 0; d = mix(26, 85, u)-re; b = 1-_f(0, .8, u); F = []; V = lambda p0, p1, k: (mix(p0[0], p1[0], k), mix(p0[1], p1[1], k)); g2 = _f(.15, 1, u)
    for gg, aa in ((V((-96, -152), (-138, -46), g2), V((-160, -30), (-292, -30), g2)), (V((-118, -166), (-112, -150), g2), V((-206, -30), (-196, -30), g2))):
        F += [os2((0, -42), 42, gg, 35), os2(gg, 34, aa, 26), Polygon([(aa[0]+x, aa[1]+y) for x, y in ((22, 30), (22, -14), (-22, -16), (-70, 14), (-74, 30))])]
    m = V((-178, -500), (-86, -372), _f(0, .7, u)); r = V((-110, -404), (70, -392), _f(0, .9, u))
    corps_ = clip('M-500 -900H500V-20H-500Z', g('translate(0 306)', homme(t=0, vide=c, mav=m, mar=r, tete=mix(-2, 6, u))))
    return p(lisse(F, 6), c)+g(f'rotate({d:.2f} 0 -40)', corps_)
def couteau20(t, u):
    """Le couteau tombe de sa main et reste sur le sable."""
    d = 26; (mx, my), _ = L11.main19(TIRS_[0]); r = math.radians(d); x, y = mx, my+306+40; hx, hy = x*C(r)-y*S(r), x*S(r)+y*C(r)-40; f = _f(TIRS_[0]+.02, TIRS_[0]+.34, t)
    return g(f'translate({mix(hx, -452, f):.1f} {mix(hy, 12, f**2):.1f}) rotate({mix(-6, -97, f):.1f})', L11.couteau19((0, 0), 1, 0))


# ------------------------------------------------------------ Meursault : la main au front, puis le revolver
def bras20(t):
    """Main avant : du front à la poche, de la poche au bout du bras ; le coup la relève."""
    a, b = rampe(43.66, 43.86, t), rampe(43.86, 44.05, t); m = (mix(-62, -34, a), mix(-668, -350, a)); m = (mix(m[0], -198, b), mix(m[1], -486, b)); k = sum(amorti(t-u, 1, 8, 20) for u in TIRS_ if t > u); q = rampe(47.0, 48.4, t)
    return (m[0]+16*abs(k)*0+mix(0, 60, q), m[1]-34*max(0, k)+mix(0, 78, q)), a, b, 20*max(0, k)
def moi20(t):
    c = L11.AV.corps(t); m, a, b, k = bras20(t); br = rampe(43.08, 43.26, t); m = (mix(c[3][0], m[0], br), mix(c[3][1], m[1], br)) if t < 43.66 else m; q = rampe(47.0, 48.4, t)
    al = (c[0], c[1], c[2], m, mix(6*br, -2, b), mix(-7*br, 2, b)-3*q); corps_ = lambda v=None: homme(t=t, allure=al, vide=v)
    return corps_, (g(f'translate({m[0]-8:.1f} {m[1]-4:.1f}) rotate({mix(-80, 0, b)+k-24*q:.1f}) scale(.95)', revolver()) if a >= 1 else ''), m


# ------------------------------------------------------------ une seule scène, du plan 19 au plan 21
FIN_M, FIN_H, FIN_R = (250, 1060, .28), (690, 1092, .28), (.694, .714, 331, 354)
def scene(t, q=1., sol=True, dy=0.):
    """Rocher, ombres et corps. q : 0 au cadre du plan 19, 1 au cadre du plan 21."""
    _, Z, V = L11.vue19(t); s0 = Z*G_.z17(t); o = V(0, 0); x1 = 268+.30*L11.AV.bassin(t); l = lambda k0, k1: (lambda k: (k, (k/k1-1)/(k0/k1-1)))(zoom(k0, k1, q))
    def pose(p0, fin): k, w = l(.30*s0, fin[2]); a, b = V(*p0); return mix(fin[0], a, w), mix(fin[1], b+dy, w), k
    kr, w = l(s0, FIN_R[0]); ky = zoom(s0, FIN_R[1], q); s = ''; co = teinte(JF, JF, q)
    R = p('M752 822L1160 838V1024C960 1010 810 950 752 822Z', co)+p('M1000 915L3000 960V1300C2000 1250 1200 1120 1000 915Z', co)+g('translate(330 -34) scale(.72 .84)', rocher())+p('M1000 915C1030 820 1034 720 1066 640L1180 560L1330 600L1700 380L3000 520V960Z', INK)+p('M1066 640L1050 800L1120 880L1180 700L1180 560Z', BN)
    s += g(f'translate({mix(FIN_R[2], o[0], w):.2f} {mix(FIN_R[3], o[1]+dy, w):.2f}) scale({kr:.4f} {ky:.4f})', R)
    corps_, arme, m = moi20(t); X, Y, K = pose((x1, 900), FIN_M); lo = mix(1.36, 1.05, q); om = teinte(INK, BR, _f(.2, .9, q))
    s += g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', ombre(g('scale(-1 1)', corps_(INK)), mix(-.52, -.5, q)*lo, lo, om))
    u = tombe(t); hx, hy, hk = pose((XA_, YA_), FIN_H)
    if u > 0: s += g(f'translate({hx-4*hk/.3:.2f} {hy+7*hk/.3:.2f}) scale({hk:.4f})', homme20(t, u, teinte(JF, BR, .55)))
    e = _f(43.00, 43.11, t); ouv = (1.6+3.6*_f(43.08, 43.50, t))*(1-_f(TIRS_[0], TIRS_[0]+.10, t)); px, py = L11.sur_lame(t, *L11.REFLET)
    if ouv > .02 and q == 0:
        an = math.atan2(900-.30*664-py, x1+10-px); L = 1600*e; w_ = math.radians(ouv); f = lambda a: '{:.1f} {:.1f}'.format(*(lambda v: (v[0], v[1]+dy))(V(px+L*C(a), py+L*S(a)))); P0 = V(px, py); s += p(f'M{P0[0]:.1f} {P0[1]+dy:.1f}L{f(an-w_)}L{f(an+w_)}Z', '#ffffff')
    if u <= 0: s += g(f'translate({hx:.2f} {hy:.2f}) scale({hk:.4f})', L11.assis17(t))
    else: s += g(f'translate({hx:.2f} {hy:.2f}) scale({hk:.4f})', homme20(t, u)+couteau20(t, u))
    k = sort(42.96, 43.06, t)*(1-_f(TIRS_[0], TIRS_[0]+.10, t))
    if k > 0: P0 = V(px, py); s += g(f'translate({P0[0]:.1f} {P0[1]+dy:.1f}) rotate({26*_f(42.96, 43.80, t):.1f}) scale({.20*k*s0:.3f})', p('M0 -210Q12 -12 150 0Q12 12 0 210Q-12 12 -150 0Q-12 -12 0 -210Z', '#ffffff'))
    if t > TIRS_[-1]:                                           # la fumée
        for i in range(9): v = (i/9+.55*t) % 1; s += el(X+(-m[0]+76)*K+12*S(5*v+2*t)*v, Y+(m[1]-20)*K-95*v, 2.5+6*v, 3+6*v, teinte(PAP, '#9fb2d0', _f(.4, 1, q)), op=.65*(1-v)*_f(TIRS_[-1], TIRS_[-1]+.3, t))
    s += g(f'translate({X:.2f} {Y:.2f}) scale({-K:.4f} {K:.4f})', corps_()+arme)
    for u_ in TIRS_:                                           # l'éclair, à la bouche du canon
        v = (t-u_+.02)/.09
        if 0 <= v < 1: s += g(f'translate({X+(-m[0]+112)*K:.1f} {Y+(m[1]-14)*K:.1f}) scale({K*(1.1-.5*v):.3f})', p('M0 -26L40 -60L58 -22L150 0L58 22L40 60L0 26L16 0Z', '#ffffff'))
    return s
XA_, YA_ = L11.XA, L11.YA


def terre(t):
    """La mer et le sable du plan 21, sans personne."""
    b = 6*S(1.9*t); d = f'M-900 {1010+b:.1f}C-300 {1010+b:.1f} -100 {992+b:.1f} 0 {984+b:.1f}C200 960 420 940 640 944S1000 930 1100 920L2000 900'
    return p('M-900 868H2000V1100H-900Z', '#1b5aa6')+G_.vagues(t, 878, 960, '#6f9fd8')+p(d+'V2600H-900Z', JF)+tr(d, PAP, 9)+grains(-60, 1140, 1030, 1420, 32, 5, '#9c6400')
def sol21(t): return terre(t)+scene(t)
G_.sol21 = L2.sol21 = L3.sol21 = sol21


CS, ZS = (424, 366), 560                                     # où les balles percent le jaune, au plan 20
def plan1921(t):
    q = douce(*REC, t); dy = BAS*rampe(A20, 44.10, t); z = zoom(ZS, 388, q); X, Y = mix(CS[0], 540, q), mix(CS[1], 440, q); ch = 1-q
    n = sum(amorti(t-u, 1, 11, 44) for u in TIRS_)*ch; s = ''
    if q > 0: s += fond(NUIT)+el(X, Y, z, z, JA)+terre(t)
    Re = zoom(1900, z, _f(0, .92, q)); s += el(X, Y, Re, Re, JA) if 0 < q < .92 else fond(JA) if q == 0 else ''
    trous = g(f'translate({X:.1f} {Y:.1f}) scale({z*(1+.03*n)/1000:.4f})', ''.join(trou(i, t) for i in range(5)).replace(JF, teinte(JF, JA, _f(47.1, 47.58, t))))
    return g(f'translate({9*n:.1f} {-7*n:.1f})', s+trous+scene(t, q, dy=dy)) if abs(n) > .01 and q == 0 else s+trous+scene(t, q, dy=dy)


def episode(t):
    if A20 <= t < 47.60: return plan1921(t)
    return L15.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
