"""Livre 2 · 11 à 14 d'un seul tenant : même plage, même soleil. Elle trace un cœur autour de lui, il en sort, la vague l'efface,
l'éclipse devient une alliance, l'alliance devient la fenêtre de Raymond. Meursault reste là, et fume.
PYTHONPATH=outils python3 …/lot9.py [instants…]"""
from lot8 import *
import lot8 as L8
from affiche import _f
import tour
from corps import pli
OUT = 'out/camus-lot9'
HZ, KP = 800, .35                                            # horizon ; taille des personnages
WD = '#c4d7ea'


# ------------------------------------------------------------ le cœur, à plat sur le sable
def cp9(u): a = 2*math.pi*u; return 580+22.5*16*S(a)**3, 1090-14.2*(13*C(a)-5*C(2*a)-2*C(3*a)-C(4*a))
_P9 = np.array([cp9(u) for u in np.linspace(.225, 1.205, 500)]); _S9 = np.r_[0, np.cumsum(np.hypot(*np.diff(_P9, axis=0).T))]
MA9 = marche.Marche(22.75, .40, 150, 14)
def trace9(t): return max(0, min(_S9[-1], _S9[-1]+KP*MA9.bassin(t)))
FXE, FYE = _P9[-1][0]+26, _P9[-1][1]+8                       # où elle s'arrête


# ------------------------------------------------------------ lui : part de l'arrêt, s'arrête sept pas plus loin
P9, N9, D9 = .44, 7, 23.30
DA9 = marche.Depart(D9, P9, 178, N9+6); MB9 = marche.Marche(D9+(N9-.6)*P9, P9, 178, N9); OF9 = DA9.X[4]-MB9.X[4]; TJ9 = DA9.T[4]
X0, Y0 = 600, 1135
def lui9(t):
    if t < TJ9: return DA9.bassin(t), DA9.corps(t)
    return OF9+MB9.bassin(t), MB9.corps(t)
XF, YF = X0-KP*OF9, Y0+26


def onde9(Y, t, d=0): return f'M-60 {Y+d+12*S(2*t):.1f}C120 {Y+d+34:.1f} 260 {Y+d-26:.1f} 420 {Y+d+4:.1f}S700 {Y+d+36:.1f} 840 {Y+d-4:.1f}S1040 {Y+d-26:.1f} 1160 {Y+d+10:.1f}'


def decor9(t, nuit):
    """Mer, sable, cœur. nuit : couleurs de l'éclipse."""
    sa, so, me, ec, tr_ = (NUIT, '#0e2d58', '#0f2f5c', '#5b87bf', '#2b63a8') if nuit else (JA, JO, BF, CR, '#4a8ad6')
    s = carre(-60, HZ, 1220, 700, sa)
    if not nuit: s += grains(-60, 1140, 930, 1400, 60, 21, JO)
    if t < 25.35:
        L = trace9(t); n = max(4, int(np.searchsorted(_S9, L))); Q = [tuple(q) for q in _P9[:n]]; s += ruban([(x+6, y+7) for x, y in Q], 28, 28, JF)+ruban(Q, 24, 24, so)+ruban([(x-2, y-3) for x, y in Q], 8, 8, JF)
        for i in range(2, DA9.n-1):
            if DA9.T[i]+1.3*P9 < t and i <= N9: d = KP*(DA9.X[i]+18); s += el(X0-d, Y0+26*d/(KP*OF9)+(4 if i % 2 else -4), 13, 5, '#a86a00')
    v = rampe(24.55, 25.30, t)-rampe(25.42, 26.25, t); Y = mix(888, 1430, v)
    mo = _f(25.35, 26.2, t)                                    # le sable mouillé sèche
    if not nuit and 25.35 < t < 26.9: s += p(onde9(max(Y, mix(1430, 900, _f(25.9, 26.9, t))), t)+f'V{HZ}H-60Z', teinte(JO, JA, _f(25.9, 26.9, t)))
    if v > .01: s += p(onde9(Y, t, 20)+f'V{HZ}H-60Z', JF if not nuit else BN, op=.5)+p(onde9(Y, t)+f'V{HZ}H-60Z', WD)+p(onde9(mix(888, Y, .82), t+.4)+f'V{HZ}H-60Z', '#4a8ad6')+p(onde9(mix(880, Y, .55), t+.9)+f'V{HZ}H-60Z', me)+tr(onde9(Y, t), ec, 20)
    else: s += p(onde9(888, t)+f'V{HZ}H-60Z', me)+tr(onde9(888, t), ec, 13)
    return s+clip(f'M-60 {HZ}H1160V880H-60Z', vagues(t, HZ+4, 880, tr_))+carre(-60, HZ-3, 1220, 6, ec if nuit else MER)


def elle9(t, vide=None):
    c = MA9.corps(t); lev = 11*rampe(25.9, 26.6, t)
    if vide: return femme(t, vide, lev, 0, c, (-70, -372) if t < 23.1 else None)
    return teinter(femme(t, None, lev+1.2*S(2*t), 0, c, (-70, -372) if t < 23.1 else None), [(JA, CR), (JO, SAB)])


def moi9(t, vide=None):
    d, c = lui9(t); mar = t > D9+.05 and t < MB9.T[-1]+.30
    if mar and not vide: return homme(t=t, allure=c)
    if mar: return homme(t=t, allure=c, vide=vide)
    if t < D9+.05: return homme(t=t, allure=c, vide=vide)
    a = rampe(MB9.T[-1]+.30, MB9.T[-1]+.62, t); mv = main9(t); return homme(t=t, mav=(mix(c[3][0], mv[0], a), mix(c[3][1], mv[1], a)), mar=(mix(c[2][0], 16, a), mix(c[2][1], -346, a)), vide=vide, tete=3*a)


def main9(t):
    b = rampe(27.55, 27.85, t)*(1-rampe(28.1, 28.4, t)); return mix(-104, -78, b)+3*S(1.5*t), mix(-556, -632, b)
CIG = MB9.T[-1]+.62


def ciel9(t):
    m = 1-(1-_f(25.95, 27.42, t))**1.8; mx, my = mix(-760, 0, m), mix(-60, 0, m); N = _f(26.85, 27.42, t); nd = noir13(27.02+.64*N) if N > 0 else ''; r = random.Random(6)
    s = carre(-700, -800, 2500, 3000, BL)
    if N > 0: s += clip(nd, carre(-700, -800, 2500, 3000, BN)+''.join(el(r.uniform(-60, 1140), r.uniform(-60, 780), a, a, MER) for a in [r.choice((2.5, 3, 4, 5)) for _ in range(80)]))
    return s, el(EX, EY, ER, ER, JA)+(el(EX+mx, EY+my, LR, LR, BN) if mx > -740 else ''), nd, N


def diamant(t):
    dia = sort(27.44, 27.64, t); e = _f(27.42, 27.90, t); s = ''
    if dia <= 0: return s
    s += tr(f'M{EX-306} {EY-60}A312 312 0 0 1 {EX-130} {EY-283}', '#ffe08a', 13, min(1, dia)*(1-_f(28.30, 28.42, t)))
    k = rampe(28.32, 28.95, t); X, Y = mix(EX, 644, k), mix(EY-ER-4, 366, k); z = mix(1.25*dia, .52, k); s += g(f'translate({X:.1f} {Y:.1f}) scale({z:.3f})', p('M0 -62L-50 -8L0 50L50 -8Z', teinte('#ffffff', INK, k))+p('M0 -62L-19 -8L0 50L19 -8Z', teinte(MER, INK, k)))
    if 0 < e < 1: s += g(f'translate({X} {Y-6}) rotate({22*e:.1f}) scale({.62*S(math.pi*e)**.7:.3f})', p('M0 -190Q11 -11 150 0Q11 11 0 190Q-11 11 -150 0Q-11 -11 0 -190Z', '#ffffff'))
    return s


def fumee9(x, y, k, sx, mv, t, b):
    """Cigarette et fumée, tenues dans la main avant."""
    if t < CIG-.15: return ''
    a = rampe(CIG-.15, CIG+.4, t); hx, hy = x+sx*k*(mv[0]-24), y+k*(mv[1]-10)
    return g(f'translate({hx:.1f} {hy:.1f}) scale({sx*k:.4f} {k:.4f}) rotate(180)', cigarette(t, 90))+(fumee(hx-sx*k*90, hy-5, t, mix(230, 300, b)*a, teinte(CR, '#8fb0dc', b), mix(1.2, .9, b)) if a > .05 else '')


TE9, TL9 = (23.02, 23.92), (22.42, 23.30)                    # elle, lui : du profil droit au profil gauche
mix9 = lambda a, b, k: (mix(a[0], b[0], k), mix(a[1], b[1], k))
_deb = lambda h, a: (pli(h, a, 156.5, 156.5, 1), a)
DEBOUT = (346, [((lambda k: (k[0], k[1]+346))(_deb(h, a)[0]), (a[0], a[1]+346), 0) for h, a in (((16, -346), (27, -34)), ((-14, -346), (-27, -34)))])
def plan1113(t, seul=False):
    """seul : sans l'anneau ni lui, que plan1314 dessine à part."""
    s, sol, nd, N = ciel9(t); s += ('' if seul else sol)+decor9(t, 0)+(clip(nd, decor9(t, 1)) if N > 0 else ''); pr = 1-N; om = teinte(JF, '#0c1f3a', N); Ye = mix(888, 1430, rampe(24.55, 25.30, t)-rampe(25.42, 26.25, t)); eau = lambda y: teinte(om, '#0d3466', _f(y-10, y+50, Ye))
    d, c = lui9(t); x, y = X0-KP*d, Y0+26*d/OF9; i = int(np.searchsorted(_S9, trace9(t))); fx, fy = _P9[min(i, 499)]; fx, fy = fx+26, fy+8
    pe, pl_ = _f(*TE9, t), _f(*TL9, t)                         # leurs demi-tours (tour.py)
    P_ = []
    lache = _f(22.80, 23.06, t)**2; an_ = math.atan2(-368*KP, 70*KP+14); an_ = an_*(1-lache)-.05*lache; L_b = math.hypot(368*KP, 70*KP+14)      # le bâton tombe sur le sable, la vague l'emporte
    b_ = tr(f'M{fx-14:.1f} {fy-4:.1f}L{fx-14+L_b*C(an_):.1f} {fy-4+L_b*S(an_):.1f}', INK, 6) if Ye < fy-8 and t < 25 else ''
    qui = (lambda v=None: elle9(t, v)) if pe >= 1 else (lambda v=None: tour.elle(t, pe, MA9.corps(t), (mix9((-70, -372), (-10, -330), lache), (-10, -330)), ((16, -330), (16, -330)), v, 1.2*S(2*t)*(v is None), (CR, SAB)))
    P_.append((fy, (g(f'translate({fx:.1f} {fy:.1f}) scale({KP*.92:.3f})', ombre(qui(eau(fy)), .30, .40*pr, eau(fy))) if pr > .02 else '')+(b_ if lache >= 1 else '')+g(f'translate({fx:.1f} {fy:.1f}) scale({KP*.92:.4f})', qui())+(b_ if lache < 1 else '')))
    if seul: return s+P_[0][1]
    lui_ = (lambda v=None: moi9(t, v)) if pl_ >= 1 else (lambda v=None: tour.lui(t, pl_, c, (c[3], c[3]), (c[2], c[2]), v))
    P_.append((y, (g(f'translate({x:.1f} {y:.1f}) scale({KP})', ombre(lui_(eau(y)), -.20, .40*pr, eau(y))) if pr > .02 else '')+g(f'translate({x:.1f} {y:.1f}) scale({KP})', lui_())+fumee9(x, y, KP, 1, main9(t), t, 0)))
    return s+''.join(q for _, q in sorted(P_, key=lambda q: q[0]))+diamant(t)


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
            a = 2*math.pi*(i+.5)/n; u = max(abs(C(a))/w, abs(S(a))/h_); q = (cx+C(a)/u, cy+S(a)/u); O.append((mix(EX+ER*C(a), q[0], k), mix(EY+ER*S(a), q[1], k)))
        r = LR*(1-rampe(28.42, 28.98, t)); qx, qy = mix(EX, cx, k), mix(EY, cy, k); s += p(poly(O), JA)+(el(qx, qy, r, r*mix(1, h_/w*.8, k), teinte(BN, '#0f2747', rampe(28.36, 28.7, t))) if r > 1 else '')+(diamant(t) if t < 29.02 else '')
    if t > 28.92: s += fenetre14(t)
    x, y, K = mix(XF, BX+140, k), mix(YF, BY+610, k), mix(KP, .72, k); p14 = 1-_f(28.46, 29.26, t); a14 = tour.angles(p14)[1]; sx = C(a14); L = rampe(30.0, 30.4, t)*(1-rampe(31.4, 31.8, t)); m0 = main9(t); mm = (mix(m0[0], -92+10*S(1.1*t), k), mix(m0[1], mix(-470, -560, L), k))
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
