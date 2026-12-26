"""Livre 2 · 11 à 14 d'un seul tenant : même plage, même soleil. Elle trace un cœur autour de lui, il en sort, la vague l'efface,
il souffle un rond de fumée qui entoure le soleil et devient une alliance ; le soleil se couche, l'alliance devient la fenêtre de Raymond.
PYTHONPATH=outils python3 …/lot9.py [instants…]"""
from lot8 import *
import lot8 as L8
from affiche import _f
import tour
from corps import pli
OUT = 'out/camus-lot9'
HZ, KP = 800, .35                                            # horizon ; taille des personnages
WD = '#c4d7ea'
Z9 = .86                                                    # la plage est vue d'un peu plus loin ; le soleil, au centre, ne change pas de place
CAM9 = f'translate({EX} {EY}) scale({Z9}) translate({-EX} {-EY})'


# ------------------------------------------------------------ le cœur, à plat sur le sable
def cp9(u): a = 2*math.pi*u; return 540+22.5*16*S(a)**3, 1090-14.2*(13*C(a)-5*C(2*a)-2*C(3*a)-C(4*a))
_P9 = np.array([cp9(u) for u in np.linspace(.225, 1.205, 500)]); _S9 = np.r_[0, np.cumsum(np.hypot(*np.diff(_P9, axis=0).T))]
MA9 = marche.Marche(22.75, .40, 150, 14)
def trace9(t): return max(0, min(_S9[-1], _S9[-1]+KP*MA9.bassin(t)))
FXE, FYE = _P9[-1][0]+26, _P9[-1][1]+8                       # où elle s'arrête


# ------------------------------------------------------------ lui : part de l'arrêt, s'arrête six pas plus loin
P9, N9, D9 = .42, 6, 23.30
DA9 = marche.Depart(D9, P9, 178, N9+6); MB9 = marche.Marche(D9+(N9-.6)*P9, P9, 178, N9); OF9 = DA9.X[4]-MB9.X[4]; TJ9 = DA9.T[4]
X0, Y0 = 560, 1135
def lui9(t):
    if t < TJ9: return DA9.bassin(t), DA9.corps(t)
    return OF9+MB9.bassin(t), MB9.corps(t)
XF, YF = X0-KP*OF9, Y0+26


NUIT9 = (26.66, 27.50)                                        # le soleil se couche, la nuit tombe
def soleil9(t): return EY+(HZ+ER+14-EY)*rampe(*NUIT9, t)
def onde9(Y, t, d=0): return f'M-180 {Y+d+12*S(2*t):.1f}H-60C120 {Y+d+34:.1f} 260 {Y+d-26:.1f} 420 {Y+d+4:.1f}S700 {Y+d+36:.1f} 840 {Y+d-4:.1f}S1040 {Y+d-26:.1f} 1160 {Y+d+10:.1f}H1280'


def decor9(t, nuit):
    """Mer, sable, cœur. nuit : de 0, plein soleil, à 1, nuit."""
    sa, so, me, ec, tr_ = (teinte(a, b, nuit) if a not in (JA, JO) else teinte(teinte(a, '#7d4a12', min(1, 2*nuit)), b, max(0, 2*nuit-1)) for a, b in ((JA, NUIT), (JO, '#0e2d58'), (BF, '#0f2f5c'), (CR, '#5b87bf'), ('#4a8ad6', '#2b63a8')))
    s = carre(-180, HZ, 1460, 1000, sa)
    if nuit < 1: s += grains(-60, 1140, 930, 1400, 60, 21, so)+grains(-120, 1200, 1390, 1540, 16, 22, so)
    if t < 25.35:
        L = trace9(t); n = max(4, int(np.searchsorted(_S9, L))); Q = [tuple(q) for q in _P9[:n]]; s += ruban([(x+6, y+7) for x, y in Q], 28, 28, JF)+ruban(Q, 24, 24, so)+ruban([(x-2, y-3) for x, y in Q], 8, 8, JF)
        for i in range(2, DA9.n-1):
            if DA9.T[i]+1.3*P9 < t and i <= N9: d = KP*(DA9.X[i]+18); s += el(X0-d, Y0+26*d/(KP*OF9)+(4 if i % 2 else -4), 13, 5, '#a86a00')
    v = rampe(24.55, 25.30, t)-rampe(25.42, 26.25, t); Y = mix(888, 1590, v)
    mo = _f(25.35, 26.2, t)                                    # le sable mouillé sèche
    if 25.35 < t < 26.9: s += p(onde9(max(Y, mix(1590, 900, _f(25.9, 26.9, t))), t)+f'V{HZ}H-180Z', teinte(so, sa, _f(25.9, 26.9, t)))
    if v > .01: s += p(onde9(Y, t, 20)+f'V{HZ}H-180Z', teinte(JF, BN, nuit), op=.5)+p(onde9(Y, t)+f'V{HZ}H-180Z', teinte(WD, '#5b87bf', nuit))+p(onde9(mix(888, Y, .82), t+.4)+f'V{HZ}H-180Z', tr_)+p(onde9(mix(880, Y, .55), t+.9)+f'V{HZ}H-180Z', me)+tr(onde9(Y, t), ec, 20)
    else: s += p(onde9(888, t)+f'V{HZ}H-180Z', me)+tr(onde9(888, t), ec, 13)
    cy = soleil9(t); f = _f(HZ-ER-90, HZ-ER+40, cy)*(1-_f(HZ+ER-70, HZ+ER+10, cy))      # le soleil touche la mer : son reflet
    if f > 0: s += clip(f'M-180 {HZ}H1280V{888}H-180Z', ''.join(p(f'M{EX-w*f+9*S(3*t+i):.0f} {HZ+8+i*14}h{2*w*f:.0f}l-10 7h{-2*w*f+20:.0f}Z', JO) for i, w in enumerate((190, 150, 168, 104, 122, 70))))
    return s+clip(f'M-180 {HZ}H1280V880H-180Z', vagues(t, HZ+4, 880, tr_))+carre(-180, HZ-3, 1460, 6, teinte(MER, ec, nuit))


def elle9(t, vide=None):
    c = MA9.corps(t); lev = 11*rampe(25.9, 26.6, t)
    if vide: return femme(t, vide, lev, 0, c, (-70, -372) if t < 23.1 else None)
    return teinter(femme(t, None, lev+1.2*S(2*t), 0, c, (-70, -372) if t < 23.1 else None), [(JA, CR), (JO, SAB)])


MAIN9 = (MB9.T[-1]+.06, MB9.T[-1]+.36)
def moi9(t, vide=None):
    d, c = lui9(t); a = rampe(*MAIN9, t); mv = main9(t); av, ar = (mix(c[3][0], mv[0], a), mix(c[3][1], mv[1], a)), (mix(c[2][0], 16, a), mix(c[2][1], -346, a))
    if t < MB9.T[-1]+.45: return homme(t=t, allure=(c[0], c[1], ar, av, c[4], mix(c[5], 3, a)), vide=vide)
    return homme(t=t, mav=av, mar=ar, vide=vide, tete=3)


def main9(t):
    b = rampe(27.55, 27.85, t)*(1-rampe(28.1, 28.4, t)); return mix(-104, -78, b)+3*S(1.5*t), mix(-556, -632, b)
CIG = MAIN9[1]


def ciel9(t):
    N = rampe(*NUIT9, t); r = random.Random(6); s = carre(-700, -800, 2500, 3000, teinte(BL, BN, N)); e = _f(.45, 1, N)
    if e > 0: s += ''.join(el(r.uniform(-60, 1140), r.uniform(-60, 780), a*e, a*e, MER) for a in [r.choice((2.5, 3, 4, 5)) for _ in range(80)])
    return s, el(EX, soleil9(t), ER, ER, teinte(JA, JO, _f(0, .35, N))) if N < 1 else '', N


# ------------------------------------------------------------ l'alliance : un rond de fumée qu'il souffle
ROND = (CIG+.03, 26.74)
def alliance9(t):
    """Le rond sort de sa bouche, monte, s'élargit jusqu'au soleil et prend sa couleur."""
    f = _f(*ROND, t)
    if f <= 0: return ''
    k = f*f*(3-2*f); x0, y0 = XF-KP*70, YF-KP*640; R = zoom(9, (LR+RO)/2, k**.9); e = mix(3, RO-LR, k**1.3)/2; w = .11*(1-k); ap = mix(.42, 1, _f(.15, .95, k)); X, Y = mix(x0, EX, k**1.5)-26*S(math.pi*k), mix(y0, EY, k**.85); n = 90; O, I = [], []
    for i in range(n):
        a = 2*math.pi*i/n; q = 1+w*S(3*a+7*t)+w*.6*S(5*a-5*t); v = 1+2.2*w*S(4*a-6*t)
        for L, z in ((O, R*q+e*v), (I, R*q-e*v)): L.append((X+z*C(a), Y+z*S(a)*ap))
    c = teinte(CR, JA, rampe(26.56, 26.84, t)); return f'<path d="{poly(O)}{poly(I)}" fill="{c}" fill-rule="evenodd"/>'


# ------------------------------------------------------------ la pierre : grande, entière dans le cadre, montée sur l'anneau
LAMPE = (L1.FE[0]+84, L1.FE[1]+79)
def diamant(t):
    dia = sort(27.02, 27.24, t); e = _f(27.00, 27.55, t); s = ''; k = rampe(28.32, 28.95, t)
    if dia <= 0: return s
    q = min(1, dia)*(1-_f(28.30, 28.42, t)); s += tr(f'M{EX-245*C(.28):.0f} {EY-245*S(.28):.0f}A245 245 0 0 1 {EX-245*C(1.05):.0f} {EY-245*S(1.05):.0f}', '#ffe08a', 11, q)
    z = mix(1.34*dia, 1, k); X, Y = mix(EX, LAMPE[0], k), mix(EY-RO+6-54*1.34*min(1, dia), LAMPE[1], k); m = lambda a, b: (mix(a[0], b[0], k), mix(a[1], b[1], k))
    P = [m(a, b) for a, b in (((-62, -14), (-34, 17)), ((-37, -50), (-16, -17)), ((37, -50), (16, -17)), ((62, -14), (34, 17)), ((0, 54), (0, 17)))]; c1, c2, c3 = (teinte(c, INK, _f(.15, .8, k)) for c in ('#ffffff', '#c4d7ea', '#8fb0dc'))
    gr = '' if k > .5 else g(f'scale({1-_f(0, .5, k):.3f})', p('M-46 -4L-30 -4L0 44L30 -4L46 -4L16 66H-16Z', JO))
    A_, B_, C_, D_, E_ = P; l = m((-24, -14), (-12, 17)); r_ = m((24, -14), (12, 17)); h = m((0, -50), (0, -17))
    s += g(f'translate({X:.1f} {Y:.1f}) scale({z:.3f})', p(poly(P), c1)+p(poly([A_, l, E_]), c2)+p(poly([r_, D_, E_]), c3)+p(poly([A_, B_, l]), c2)+p(poly([l, h, r_]), c2)+p(poly([r_, C_, D_]), c3)+gr)
    if 0 < e < 1: s += g(f'translate({X+30} {Y-44}) rotate({22*e:.1f}) scale({.38*S(math.pi*e)**.7:.3f})', p('M0 -190Q11 -11 150 0Q11 11 0 190Q-11 11 -150 0Q-11 -11 0 -190Z', '#ffffff'))
    return s


def fumee9(x, y, k, sx, mv, t, b):
    """Cigarette et fumée, tenues dans la main avant."""
    if t < CIG-.15: return ''
    a = rampe(CIG-.15, CIG+.4, t); hx, hy = x+sx*k*(mv[0]-24), y+k*(mv[1]-10)
    return g(f'translate({hx:.1f} {hy:.1f}) scale({sx*k:.4f} {k:.4f}) rotate(180)', cigarette(t, 90))+(fumee(hx-sx*k*90, hy-5, t, mix(230*min(1, k/KP), 300, b)*a, teinte(CR, '#8fb0dc', b), mix(1.2*min(1, k/KP), .9, b)) if a > .05 else '')


TE9, TL9 = (23.02, 23.92), (22.42, 23.30)                    # elle, lui : du profil droit au profil gauche
mix9 = lambda a, b, k: (mix(a[0], b[0], k), mix(a[1], b[1], k))
_deb = lambda h, a: (pli(h, a, 156.5, 156.5, 1), a)
DEBOUT = (346, [((lambda k: (k[0], k[1]+346))(_deb(h, a)[0]), (a[0], a[1]+346), 0) for h, a in (((16, -346), (27, -34)), ((-14, -346), (-27, -34)))])
def plan1113(t, seul=False):
    """seul : sans l'anneau ni lui, que plan1314 dessine à part."""
    s, sol, N = ciel9(t); s += ('' if seul else sol)+decor9(t, N); pr = 1-N; om = teinte(JF, '#0c1f3a', N); Ye = mix(888, 1590, rampe(24.55, 25.30, t)-rampe(25.42, 26.25, t)); eau = lambda y: teinte(om, '#0d3466', _f(y-10, y+50, Ye))
    d, c = lui9(t); x, y = X0-KP*d, Y0+26*d/OF9; i = int(np.searchsorted(_S9, trace9(t))); fx, fy = _P9[min(i, 499)]; fx, fy = fx+26, fy+8
    pe, pl_ = _f(*TE9, t), _f(*TL9, t)                         # leurs demi-tours (tour.py)
    P_ = []
    lache = _f(22.80, 23.06, t)**2; an_ = math.atan2(-368*KP, 70*KP+14); an_ = an_*(1-lache)-.05*lache; L_b = math.hypot(368*KP, 70*KP+14)      # le bâton tombe sur le sable, la vague l'emporte
    b_ = tr(f'M{fx-14:.1f} {fy-4:.1f}L{fx-14+L_b*C(an_):.1f} {fy-4+L_b*S(an_):.1f}', INK, 6) if Ye < fy-8 and t < 25 else ''
    qui = (lambda v=None: elle9(t, v)) if pe >= 1 else (lambda v=None: tour.elle(t, pe, MA9.corps(t), (mix9((-70, -372), (-10, -330), lache), (-10, -330)), ((16, -330), (16, -330)), v, 1.2*S(2*t)*(v is None), (CR, SAB)))
    P_.append((fy, (g(f'translate({fx:.1f} {fy:.1f}) scale({KP*.92:.3f})', ombre(qui(eau(fy)), .30, .40*pr, eau(fy))) if pr > .02 else '')+(b_ if lache >= 1 else '')+g(f'translate({fx:.1f} {fy:.1f}) scale({KP*.92:.4f})', qui())+(b_ if lache < 1 else '')))
    if seul: return g(CAM9, s+P_[0][1])
    lui_ = (lambda v=None: moi9(t, v)) if pl_ >= 1 else (lambda v=None: tour.lui(t, pl_, c, (c[3], c[3]), (c[2], c[2]), v))
    P_.append((y, (g(f'translate({x:.1f} {y:.1f}) scale({KP})', ombre(lui_(eau(y)), -.20, .40*pr, eau(y))) if pr > .02 else '')+g(f'translate({x:.1f} {y:.1f}) scale({KP})', lui_())+fumee9(x, y, KP, 1, main9(t), t, 0)))
    return g(CAM9, s+''.join(q for _, q in sorted(P_, key=lambda q: q[0]))+alliance9(t)+diamant(t))


# ------------------------------------------------------------ 13 → 14 : le mur monte entre eux, l'anneau devient la fenêtre
BX, BY = 80, 850
def fenetre14(t):
    x0, y0, x1, y1 = L1.FE; k = L1.brasleve(t); ch = sum(amorti(t-u, 1, 6, 30) for u in L1.COUPS); op = rampe(28.92, 29.16, t); q = ''
    xh = x0+mix(170, 196, rampe(28.7, 29.7, t))+12*S(1.6*(t-28.6)); q += g(f'translate({xh:.1f} {y1+250}) scale(.80)', homme(t=t, vide=INK, mav=(mix(-70, 60, k), mix(-330, -790, k)), penche=-5*(1-k)*(t > 30.4), pli_av=1 if k > .3 else -1))
    dw = 70*rampe(30.8, 31.4, t); q += g(f'translate({x0+30-10*rampe(30.6, 31.0, t):.1f} {y1+275+dw:.1f}) scale(-.72 .72)', femme(t, INK, 0, 12*rampe(30.5, 31.3, t)))
    lx = x0+84+26*ch; q += tr(f'M{x0+84} {y0}L{lx:.0f} {y0+64}', INK, 7)+p(f'M{lx-34:.0f} {y0+96}L{lx-16:.0f} {y0+62}H{lx+16:.0f}L{lx+34:.0f} {y0+96}Z', INK)
    r = clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', rideau(x0, y0, x1, y1, t, teinte(JA, '#ffd15a', max(0, .5*ch)), JO)+q)
    return g('translate(0 0)', p(f'M{x0-20} {y0-20}H{x1+20}V{y1+20}H{x0-20}Z', BL)+r+carre(x0-30, y1+16, 360, 22, BL), op)


def fin14(t): return mix(1, 0, 0), 0
def plan1314(t):
    """D'une seule traite : le mur de l'immeuble monte derrière lui et cache Marie ; l'anneau se referme en carré de lumière."""
    h = 1-rampe(28.30, 29.02, t); D = 1800*h**1.15; k = rampe(28.36, 29.05, t); s = plan1113(t, True) if t < 29.02 else ''
    mur = g(f'translate(0 {D:.1f})', L1.facade(t).replace(fond(BN), '')+carre(-600, -412, 2300, 20, BL)+carre(BX, BY, 300, 430, '#081528'))
    s += mur if D > 0 else L1.facade(t)+carre(BX, BY, 300, 430, '#081528')
    if t < 29.18:                                               # l'anneau : le bord devient carré, la lumière remplit le milieu
        x0, y0, x1, y1 = L1.FE; n = 96; cx, cy, w, h_ = (x0+x1)/2, (y0+y1)/2, (x1-x0)/2, (y1-y0)/2; O = []
        for i in range(n):
            a = 2*math.pi*(i+.5)/n; u = max(abs(C(a))/w, abs(S(a))/h_); q = (cx+C(a)/u, cy+S(a)/u); O.append((mix(EX+RO*Z9*C(a), q[0], k), mix(EY+RO*Z9*S(a), q[1], k)))
        r = LR*Z9*(1-rampe(28.42, 28.98, t)); qx, qy = mix(EX, cx, k), mix(EY, cy, k); I = [(qx+r*C(2*math.pi*i/n), qy+r*mix(1, h_/w*.8, k)*S(2*math.pi*i/n)) for i in range(n)]; s += f'<path d="{poly(O)}{poly(I) if r > 1 else ""}" fill="{JA}" fill-rule="evenodd"/>'+(g(f'translate({EX} {EY}) scale({mix(Z9, 1, k):.4f}) translate({-EX} {-EY})', diamant(t)) if t < 29.02 else '')
    if t > 28.92: s += fenetre14(t)
    x, y, K = mix(EX+Z9*(XF-EX), BX+140, k), mix(EY+Z9*(YF-EY), BY+610, k), mix(KP*Z9, .72, k); p14 = 1-_f(28.46, 29.26, t); a14 = tour.angles(p14)[1]; sx = C(a14); L = rampe(30.0, 30.4, t)*(1-rampe(31.4, 31.8, t)); m0 = main9(t); mm = (mix(m0[0], -92+10*S(1.1*t), k), mix(m0[1], mix(-470, -560, L), k))
    cig = fumee9(x+K*68*S(a14), y, K, sx, mm, t, k); moi = g(f'translate({x:.1f} {y:.1f}) scale({K:.4f})', tour.lui(t, p14, DEBOUT, ((-4, -346), mm), (mm, (16, -346)), None, mix(3, 6, k)))
    s += moi+cig if p14 > .5 else cig+moi
    s += g(f'translate(0 {D:.1f})', carre(BX-46, BY+330, 392, 20, BL)+''.join(tr(f'M{q} {BY+344}V{BY+500}', BL, 8) for q in range(BX-36, BX+346, 34))+carre(BX-46, BY+494, 392, 22, BL))
    z = 1+.03*_f(29.2, 32, t); return g(f'translate(540 {mix(700, 640, k):.1f}) scale({z:.4f}) translate(-540 -700)', s)


L4.plan1112 = plan1113
def episode(t):
    if 21.12 <= t < 28.30: return plan1113(t)
    if 28.30 <= t < 32.02: return plan1314(t)
    return L7.episode(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
