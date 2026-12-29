"""Livre 2 · 1 et 2, idée D de plan1b.py : à l'asile une fenêtre s'éteint, la nouvelle court sur les fils du télégraphe, le jour se lève, il a le télégramme.
La caméra part de la fenêtre et recule jusqu'à lui ; puis, comme avant, elle entre dans le télégramme (3) et il le baisse sur le chemin (4).
PYTHONPATH=outils python3 …/lot28.py [début fin | instants…]"""
from lot27 import *
import lot27 as L27, lot3 as L3, lot18 as L18, lot20 as L20
from lot20 import ar, pigeon, OMB_
from affiche import _f
OUT = 'out/camus-lot28'
X1, Y1_, K1 = 634, 1000, .36                                 # lui, au-dessus du sous-titre
MAINL = (2.16, 2.74)                                         # la nouvelle passe au-dessus de lui : il déplie le télégramme
OFF = (1.36, 1.46)                                           # « morte » : la fenêtre s'éteint
FILS = (1.46, 2.72)                                          # la nouvelle court, de l'asile jusqu'à nous
JOUR = (1.80, 2.50)
HP = 1120
POT = [(176, 1262, 1.), (338, 900, .48), (456, 772, .262), (566, 712, .155), (660, 686, .095)]
FEN = (824, 536)
NUIB = L3.NUI+[('#ffc94f', '#193a66')]


# ------------------------------------------------------------ la caméra
def base(t):
    """Centre et grossissement : d'abord la fenêtre, puis tout le paysage ; elle ne s'arrête jamais."""
    t = min(t, 4.7); q = douce(-.10, 3.85, t); Z = zoom(2.9, 1.0, q)*(1+.018*max(0, t-2.8))
    return mix(850, 540, q), mix(566, 680, q), max(Z, 1.0)
def vue_(t): cx, cy, Z = base(t); return f'translate(540 680) scale({Z:.5f}) translate({-cx:.3f} {-cy:.3f})'
def cam(t):
    """Celle de lot18, partie d'une vue quelconque : elle entre dans le télégramme."""
    cx, cy, zb = base(t); k = douce(*L18.TZ, t); a = math.radians(-9); lx, ly = -148-L18.CY_*S(a), -504+L18.CY_*C(a); x, y = 540+(X1+lx*K1-cx)*zb, 680+(Y1_+ly*K1-cy)*zb
    s = L18.S0; Z = zoom(1, s/(K1*zb), k); w = (1-1/Z)/(1-K1*zb/s); e = zoom(1, L18.S1/L18.S0, rampe(*L18.PRES, t))*(1+.022*_f(4.3, 5.4, t))
    c = f'translate(540 640) scale({e:.5f}) rotate({8*k:.3f}) scale({Z:.5f}) translate({-mix(540, x, w):.3f} {-mix(640, y, w):.3f})'; return c, c+f' {vue_(t)} translate({X1} {Y1_}) scale({K1})'
L18.cam = cam


# ------------------------------------------------------------ le décor
def cypres1(x, y, k): return g(f'translate({x} {y}) scale({k})', p(poly(lissage([(0, -150, 1), (19, -88), (22, -30), (0, 4, 1), (-22, -30), (-19, -88)], 8)), BF)+p('M0 -146C16 -90 20 -40 2 2C10 -40 8 -100 0 -146Z', BL))
@lru_cache(None)
def pays1():
    """Les collines, le chemin blanc, l'asile. Couleurs de jour ; la nuit les remplace."""
    s = p('M-200 660C160 560 330 590 470 650C640 560 860 520 1300 620V1700H-200Z', JO)+p('M430 760C560 640 720 610 850 616C960 620 1040 640 1300 690V1700H-200V830C140 730 300 740 430 760Z', JA)
    s += p('M-200 930C200 850 420 900 620 960C800 1010 980 990 1300 920V1700H-200Z', '#ffc94f')
    s += p('M806 664C770 700 694 730 684 790C674 860 764 900 804 980C848 1066 838 1210 796 1500H1180C1140 1230 1080 1050 990 956C922 884 774 850 776 798C778 750 822 712 850 664Z', PAP)
    r = random.Random(4); n = 0
    while n < 30:
        x, y = r.uniform(-20, 1100), r.uniform(790, 1340)
        if (y < 900 and x > 620) or (640 < x < 1130 and y > 900) or (520 < x < 700 and y > 780) or abs(x-176) < 40: n += .2; continue
        s += L20.touffe(x, y, .55+(y-700)/540); n += 1
    for x, y, k in ((62, 1040, .9), (330, 1256, 1.1), (1040, 846, .62)): s += L20.agave(x, y, k)
    # l'asile
    s += p('M706 656L640 690H1000L1060 656Z', JF)+carre(706, 520, 330, 140, PAP)+carre(1006, 520, 30, 140, SAB)+carre(706, 644, 330, 16, SAB)+carre(696, 506, 350, 18, CR)+carre(700, 524, 342, 5, OMB_)
    s += carre(806, 452, 126, 208, CR)+carre(912, 452, 20, 208, SAB)+carre(798, 440, 142, 16, CR)+carre(802, 456, 134, 5, OMB_)+carre(858, 402, 22, 40, CR)+carre(874, 402, 6, 40, OMB_)+carre(854, 397, 30, 7, CR)+ar(863, 410, 12, 20, BF)+tr('M869 397V378', BF, 3)
    s += ar(841, 590, 56, 70, PAP)+ar(846, 596, 46, 64, BL)+tr('M869 598V660', BF, 3)+el(865, 632, 1.6, 1.6, CR)+el(873, 632, 1.6, 1.6, CR)+carre(834, 658, 70, 5, CR)+carre(828, 663, 82, 5, PAP)
    F = [(x, y) for y in (540, 602) for x in (726, 766, 948, 984)]+[(824, 474), (890, 474), (824, 536), (890, 536)]
    for x, y in F: s += carre(x-3, y-3, 24, 39, CR if x < 806 or x > 932 else PAP)+carre(x, y, 18, 33, BF)+carre(x-5, y+34, 28, 4, CR)+carre(x-4, y+38, 26, 2, OMB_)+''.join(carre(a, y-1, 6.5, 34, BL)+''.join(tr(f'M{a+1.4} {y+b}h3.7', BF, 1.2) for b in range(4, 32, 5)) for a in (x-10.5, x+22))
    return s+cypres1(676, 664, .84)+cypres1(1062, 664, .92)+cypres1(640, 676, .6)
def attaches():
    T = []
    for x, y, k in POT: T.append([(x+sg*(l-12)*k, y-HP*k+dy*k-24*k) for dy, l in ((70, 96), (170, 78)) for sg in (-1, 1)])
    return [[(a-520, b-230) for a, b in T[0]]]+T+[[(806, 466+4*i) for i in range(4)]]
ATT = attaches()
def fil_(A_, B_, u):
    (a, b), (c, d) = A_, B_; mx, my = (a+c)/2, (b+d)/2+abs(c-a)*.16; return (1-u)**2*a+2*u*(1-u)*mx+u*u*c, (1-u)**2*b+2*u*(1-u)*my+u*u*d
_L = np.array([fil_(P[1], Q[1], u) for P, Q in list(zip(ATT, ATT[1:]))[::-1] for u in np.linspace(1, 0, 40)[:None]])      # le trajet de la nouvelle : le fil du haut, de l'asile vers nous
_LD = np.r_[0, np.cumsum(np.hypot(*np.diff(_L, axis=0).T))]
def sur_fil(d): return float(np.interp(d, _LD, _L[:, 0])), float(np.interp(d, _LD, _L[:, 1]))


def lui1(t, om=False):
    """Meursault : les bras le long du corps, puis la main monte et le papier se déplie dans ses doigts."""
    l = rampe(*MAINL, t); u = rampe(MAINL[0]+.10, MAINL[1]+.06, t); cal = (1-rampe(3.5, 4.06, t))*l; bal = 1.6*S(2.1*t)*cal; hx, hy = mix(-26, MAIN[0], l)-34*S(math.pi*l), mix(-338, MAIN[1], l)+bal; a = -62*(1-l)
    kw = dict(t=t, mar=(16, -346), mav=(hx, hy), tete=(-9+(0 if om else 2*S(1.7*t)))*l, main_av=False); r = f'translate({hx:.2f} {hy:.2f}) rotate({a:.2f}) translate({-MAIN[0]} {-MAIN[1]})'; e = max(.001, u)
    pap = lambda q: g(f'{r} translate({MAIN[0]} {MAIN[1]}) scale({mix(.10, 1, l):.4f} {mix(.02, 1, u):.4f}) translate({-MAIN[0]} {-MAIN[1]}) translate(-148 -504) rotate({-9+1.2*S(3.1*t)*cal:.2f})', q) if u > 0 else ''
    if om: return homme(vide=INK, **kw)+pap(p('M-54 -95H54V55H-54Z', INK))
    return homme(**kw)+pap(L3.TELEGRAMME())+g(r, PINCE)
def plan12(t, lui=True):
    t0 = t; k = rampe(*JOUR, t); j = douce(2.60, 4.0, t); th = math.radians(mix(50, -47, j)-1.2*max(0, t-2.35)*(1-j)); s = fond(teinte(BN, teinte(BL, BF, .55*abs(S(th))), k))
    r = random.Random(8); q = ''
    for i in range(110):
        a = r.choice((1.8, 2.4, 3, 4)); x, y = r.uniform(-20, 1100), r.uniform(-20, 620); e = a*(1-k)*(.8+.2*S(3*t+i)); q += el(round(x), round(y), round(e, 2), round(e, 2), CR if i % 5 else JA) if k < 1 else ''
    # le soleil se lève derrière l'asile, puis recule dans le ciel : « ou peut-être hier »
    lv = sort(1.95, 2.75, t); y = 560-392*max(0, C(th))**.8; q += el(round(540+394*S(th), 2), round(y+330*(1-lv), 2), 112, 112, JA) if t > 1.95 else ''
    d = pays1()
    if k < 1:
        for i, (a, b) in enumerate(NUIB): d = d.replace(f'"{a}"', f'"@{i}"')
        for i, (a, b) in enumerate(NUIB): d = d.replace(f'"@{i}"', f'"{teinte(b, a, k)}"')
    q += d; al = 1-rampe(*OFF, t); x, y = FEN
    if al > 0: q += carre(x-3, y-3, 24, 39, teinte(teinte('#234872', PAP, k), '#ffd873', al))+carre(x, y, 18, 33, teinte('#0b1c36', JA, al))+tr(f'M{x+9} {y}V{y+33}M{x} {y+15}H{x+18}', teinte('#0b1c36', JF, al), 1.8)
    # les poteaux, leurs ombres, les fils
    C1, CF, CI = teinte('#04101f', INK, k), teinte('#3f6ea8', INK, k), teinte('#8fb8ea', CR, k); ox, oy = -1.0*S(th), .50*C(th)
    for x, y, h in POT:
        if lv > 0: L_ = .40*HP*h*lv; q += p(f'M{x-12*h:.1f} {y}L{x-9*h+ox*L_:.1f} {y+oy*L_:.1f}L{x+9*h+ox*L_:.1f} {y+oy*L_:.1f}L{x+12*h:.1f} {y}Z', JF)
    if lv > 0:
        om = lui1(t, True); q += g(f'translate({X1} {Y1_}) scale({K1})', ombre(om, ox*lv, oy*lv, INK))
    for x, y, h in POT[::-1]:
        q += p(f'M{x-13*h:.1f} {y}L{x-9*h:.1f} {y-HP*h:.1f}h{18*h:.1f}L{x+13*h:.1f} {y}Z', C1)
        for dy, l in ((70, 96), (170, 78)): yb = y-HP*h+dy*h; q += carre(round(x-l*h, 2), round(yb, 2), round(2*l*h, 2), round(15*h, 2), C1)+''.join(carre(round(x+sg*(l-12)*h-7*h, 2), round(yb-26*h, 2), round(14*h, 2), round(26*h, 2), CI) for sg in (-1, 1))
    for P, Q in zip(ATT, ATT[1:]):
        for a, b in zip(P, Q): w = max(1.4, 5*(abs(b[0]-a[0])/300)**.6); q += f'<path d="M{a[0]:.1f} {a[1]:.1f}Q{(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2+abs(b[0]-a[0])*.16:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{CF}" stroke-width="{w:.2f}"/>'
    # la nouvelle : un point de lumière et sa traîne, de plus en plus gros en venant vers nous
    if FILS[0] < t < FILS[1]+.4:
        u = (t-FILS[0])/(FILS[1]-FILS[0]); f = lambda v: _LD[-1]*(max(0, v)**2.1*.93+.07*max(0, v)); n = 26; V = np.linspace(u-.20, u, n)
        for v0, v1, e in zip(V, V[1:], np.linspace(.08, 1, n)):
            if v1 <= 0 or v0 >= 1: continue
            (a, b), (c, d_) = sur_fil(f(v0)), sur_fil(f(min(1, v1))); g_ = np.interp(f(v1)/_LD[-1], (0, 1), (2.0, 9)); q += tr(f'M{a:.1f} {b:.1f}L{c:.1f} {d_:.1f}', JA, round(g_*e, 2))
        if u < 1: a, b = sur_fil(f(u)); R = np.interp(f(u)/_LD[-1], (0, 1), (4.2, 17))*sort(0, .10, u); q += el(round(a, 1), round(b, 1), round(R*1.45, 2), round(R*1.45, 2), '#ffd873', op=.35)+el(round(a, 1), round(b, 1), round(R, 2), round(R, 2), JA)
    # trois oiseaux sur les fils du bas
    for i, (seg, w_, u, sg, e) in enumerate(((1, 3, .30, 1, .95), (1, 3, .47, -1, .85), (0, 3, .74, 1, 1.05))):
        a, b = fil_(ATT[seg][w_], ATT[seg+1][w_], u); q += g(f'translate({a:.1f} {b-1:.1f}) rotate({4*S(1.7*t+2*i):.2f})', pigeon(0, 0, sg, e)).replace(BF, C1)
    if lui: q += g(f'translate({X1} {Y1_}) scale({K1})', lui1(t))
    return s+g(vue_(t0), q)
L3.plan12 = plan12


def episode(t): return L27.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
