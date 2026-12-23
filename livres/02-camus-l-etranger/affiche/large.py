"""Livre 2 · pilotes animés, vus de loin : 2 (la place cadran), 17 (la plage), 20 → 21 (le soleil percé).
PYTHONPATH=outils python3 livres/02-camus-l-etranger/affiche/large.py [instants…]   sans argument : rendu complet"""
from pistes_large import *
from affiche import _f
import marche
OUT = 'out/camus-large'


# ------------------------------------------------------------ 2 : la place est un cadran, il en est l'aiguille
PX, PY, PK = 560, 972, .36
def plan2(t):
    j = douce(2.60, 4.10, t); th = math.radians(mix(50, -47, j)-1.2*(t-2.08)*(1-j)-7*rampe(3.9, 4.6, t)*j-2.2*max(0, t-4.4))      # soleil : 0 = midi
    s = fond(teinte(BL, BF, .55*abs(S(th))))+el(540+394*S(th), 540-392*C(th)**.8, 112, 112, JA)
    s += g('translate(-60 -58)', alger())+g('translate(-470 -40)', alger())+p('M-200 430H1300V640H-200Z', PAP)+p('M-200 420H1300V444H-200Z', '#fffaf0')+p('M-200 444H1300V454H-200Z', SAB)+p('M-200 612H1300V640H-200Z', SAB)
    for x in (150, 905): s += p(f'M{x-8} 496H{x+72}V640H{x-8}Z', '#fffaf0')+p(f'M{x} 504H{x+64}V640H{x}Z', BL)+tr(f'M{x+32} 504V640', BF, 4)
    s += p('M-200 638H1300V1700H-200Z', JA)+p('M-200 638H1300V646H-200Z', JO)
    rx, ry = 600, 296; s += el(PX, PY, rx, ry, 'none', JF, 9)+el(PX, PY, rx*.80, ry*.80, 'none', JF, 5)
    for i, b in enumerate(range(0, 360, 15)):
        u, v = S(math.radians(b)), -C(math.radians(b)); q0 = .83 if i % 3 else .74
        s += tr(f'M{PX+rx*q0*u:.0f} {PY+ry*q0*v:.0f}L{PX+rx*.965*u:.0f} {PY+ry*.965*v:.0f}', JF, 9 if i % 3 else 17)
    bal = 1.6*S(2.1*t); kw = dict(t=t, mar=(16, -346), mav=(MAIN[0], MAIN[1]+bal), tete=-9+2*S(1.7*t), main_av=False); T_ = f'translate(-148 {-504+bal:.1f}) rotate({-9+1.2*S(3.1*t):.2f})'
    om = homme(vide=INK, **kw)+g(T_, p('M-54 -68H54V68H-54Z', INK))
    s += pose_(PX, PY, PK, homme(**kw)+g(T_, telegramme())+g(f'translate(0 {bal:.1f})', PINCE), om, -1.46*S(th), .93*C(th), INK)
    k = 1-douce(2.0, 3.02, t); z = zoom(1+.03*_f(2.6, 4.1, t), 32, k); w = max(0, min(1, (1-1/z)/(1-1/32))) if k > 0 else 0
    gx, gy = mix(540, PX-148*PK, w), mix(680, PY-504*PK, w)
    return g(f'translate(540 {mix(680, 640, w):.1f}) rotate({9*k:.2f}) scale({z:.4f}) translate({-gx:.2f} {-gy:.2f})', s)


# ------------------------------------------------------------ 17 : la plage
M1, M2 = marche.Marche(40.02, .55, 184), marche.Marche(40.66, .60, 174)      # Meursault s'arrête le premier


OMBRE_AUTRE = 1
def autre(t): return homme(t=t+1, allure=M2.corps(t), vide=PAP)        # l'Arabe : remplacé dans lot11.py par quelqu'un d'assis
def z17(t): return 1+.07*(max(0, min(t, 43.0)-38.5)/3.2)      # une seule caméra, sans arrêt, du plan 17 au plan 19


def plage(t, h=1., dy=0., soleil=None, seules=False):
    """La plage. seules : les ombres sans les corps, que le plan 18 dessine lui-même. La caméra s'approche (k) : le soleil et l'horizon ne bougent pas, le sol grandit. h : la mer se déplie depuis l'horizon."""
    k = zoom(.36, 1, douce(36.7, 38.75, t)); R = mix(300, 214, douce(36.7, 38.75, t))+32*_f(38.4, 41.7, t)
    s = fond(teinte('#fffaf0', BL, rampe(36.0, 36.8, t)))+(el(*soleil, JA) if soleil else el(470, 326, R, R, JA))+p(f'M-60 {420+dy:.0f}H1160V1500H-60Z', JA)
    b = 7*S(1.9*t); q = p('M-1800 420H3000V900H-1800Z', BF)+vagues(t, 430, 640)+vagues(t+3, 430, 640).replace('<path', '<path transform="translate(-1500 0)"')+vagues(t+5, 430, 640).replace('<path', '<path transform="translate(1500 0)"')
    c = lambda d, e: f'M-1800 {1050+e}C-900 {1010+e} -400 {900+e} -60 {772+d:.1f}C160 {700+d:.1f} 330 {604+d*.6:.1f} 620 {596+d*.4:.1f}S1000 560 1160 536S2000 500 3000 505'
    q += p(c(b, 0)+'V4600H-1800Z', JO)+p('M-1800 1062C-900 1022 -400 912 -60 784C160 712 330 614 620 604S1000 566 1160 542S2000 508 3000 512V4600H-1800Z', JA)+tr(c(b, 0), '#fffaf0', 17)
    q += g('translate(330 -34) scale(.72 .84)', rocher())+p('M752 822L1160 838V1024C960 1010 810 950 752 822Z', JF)+grains(-60, 1140, 830, 1420, 58, 3, JO)+grains(-1700, 2800, 1100, 4000, 70, 8, JO)
    lo = 1.06+.30*rampe(39.2, 41.7, t); x1, x2 = 268+.30*M1.bassin(t), 806-.30*M2.bassin(t)
    for n in range(M1.n-1):                                     # une empreinte là où le pied s'est posé, visible quand il se lève
        if t > M1.T[n]+1.3*M1.P: q += el(268+.30*(M1.X[n]+20), 903+(5 if n % 2 else -3), 11, 4.5, JF)
    for n in range(1, 40): q += el(268+.30*(M1.X[0]-n*M1.L+20), 903+(5 if n % 2 else -3), 11, 4.5, JF)
    c1 = M1.corps(t); v = autre(t)
    q += pose_(x1, 900, .30, '' if seules else homme(t=t, allure=c1), homme(t=t, allure=c1, vide=INK), -.52*lo, lo, INK, -1)+(pose_(x2, 868, .30, '' if seules else v, v, .62*lo*(1-_f(930, 1010, x2))*OMBRE_AUTRE, lo*(1-_f(930, 1010, x2))*OMBRE_AUTRE+.001, PAP) if x2 < 1060 else '')
    q += p('M1000 915C1030 820 1034 720 1066 640L1180 560L1330 600L1700 380L3000 520V960Z', INK)+p('M1066 640L1050 800L1120 880L1180 700L1180 560Z', BN)+p('M1000 915L3000 960V1300C2000 1250 1200 1120 1000 915Z', JF)
    s += g(f'translate(540 {420+dy:.1f}) scale({k:.4f} {k*h:.4f}) translate(-540 -420)', q)
    z = z17(t); return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s)


def plan17(t): return plage(t)


# ------------------------------------------------------------ 20 et 21
def sol21(t):
    b = 6*S(1.9*t); q = p('M-900 868H2000V1100H-900Z', '#1b5aa6')+vagues(t, 878, 960, '#6f9fd8')
    q += p(f'M-900 {1010+b:.1f}C-300 {1010+b:.1f} -100 {992+b:.1f} 0 {984+b:.1f}C200 960 420 940 640 944S1000 930 1100 920L2000 900V2600H-900Z', JF)+tr(f'M-900 {1010+b:.1f}C-300 {1010+b:.1f} -100 {992+b:.1f} 0 {984+b:.1f}C200 960 420 940 640 944S1000 930 1100 920L2000 900', PAP, 9)
    q += g('translate(560 330) scale(.50 .60)', rocher())+grains(-60, 1140, 1030, 1420, 32, 5, '#9c6400')
    baisse = rampe(47.0, 48.4, t); kw = dict(t=t, mav=(mix(-150, -128, baisse), mix(-436, -396, baisse)), mar=(16, -334), tete=-7-3*baisse); m = kw['mav']
    for i in range(9):                                     # la fumée
        u = (i/9+.55*t) % 1; q += el(250+(-m[0]+76)*.28+12*S(5*u+2*t)*u, 1060+(m[1]-20)*.28-95*u, 2.5+6*u, 3+6*u, '#9fb2d0', op=.65*(1-u))
    q += pose_(250, 1060, .28, homme(**kw)+g(f'translate({m[0]-8:.1f} {m[1]-4:.1f}) rotate({-14-14*baisse:.1f}) scale(.95)', revolver()), homme(vide='#4a2f00', **kw), -.5, mix(.95, 1.10, _f(46.5, 48, t)), '#4a2f00', -1)
    q += g('translate(690 1092) scale(.44)', g('translate(-4 18)', gisant('#4a2f00'))+gisant(PAP))
    return q


def plan2021(t):
    c = douce(46.46, 47.56, t); z = zoom(640*(1+.09*_f(43.9, 46.46, t)), 400, c)*(1-.035*rampe(47.3, 48.3, t)); k = z/400
    X, Y = 540, mix(640, 440, c); n = sum(rampe(u, u+.12, t) for u in TIRS)/5; ch = 1-c
    dx = sum(amorti(t-u, 26, 9, 46) for u in TIRS)*ch; dy = sum(amorti(t-u, -22, 9, 38) for u in TIRS)*ch; choc = sum(amorti(t-u, .035, 10, 40) for u in TIRS)
    s = fond(teinte(BL, NUIT, n))+g(f'translate({X+dx:.1f} {Y+dy:.1f}) scale({z*(1+choc)/1000:.4f})', el(0, 0, 1000, 1000, JA)+''.join(trou(i, t) for i in range(5)))
    if c > 0:                                                  # le sol, plus proche que le soleil, recule plus vite
        q = sol21(t)
        s += g(f'translate({X} {Y:.1f}) scale({k**2.3:.4f}) translate(-540 -440)', q)
    return s


def dessin(t): return plan2(t) if t < 10 else plan17(t) if t < 43 else plan2021(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else:
        for a, b in PASSAGES: rendre(dessin, OUT, a, b)
