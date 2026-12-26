"""Livre 2 · plans refaits et animés : 1 à 7, 15, 22 à 24, 28-29. PYTHONPATH=outils python3 …/lot3.py [instants…]"""
import os
from reprises2 import *
import lot1 as L1, lot2 as L2
from affiche import _f
from scene import chute
from shapely.geometry import Polygon as Poly_, box
from shapely.ops import unary_union
OUT = 'out/camus-lot3'
from corps import chemin as L2_chemin, os_
def anneau(P): return list(P.exterior.coords)[:-1]


# ------------------------------------------------------------ 1 et 2 : la nuit, une fenêtre s'éteint, le soleil se lève, puis recule
NUI = [(CR, '#2c568a'), (PAP, '#234872'), (SAB, '#1b3a61'), ('#d3bd88', '#152f52'), (BF, '#0b1c36'), (BL, '#0f2747'), (JA, '#122c52'), (JO, '#17345c'), (JF, '#1f4473')]
def ville(k):
    s = g('translate(-60 -58)', alger())+g('translate(-470 -40)', alger())+carre(-200, 430, 1500, 210, PAP)+carre(-200, 420, 1500, 24, CR)+carre(-200, 444, 1500, 10, SAB)+carre(-200, 612, 1500, 28, SAB)
    for x in (150, 905): s += carre(x-8, 496, 80, 144, CR)+carre(x, 504, 64, 136, BL)+tr(f'M{x+32} 504V640', BF, 4)
    s += carre(-200, 638, 1500, 1100, JA)+carre(-200, 638, 1500, 8, JO)+el(PX, PY, 600, 296, 'none', JF, 9)+el(PX, PY, 480, 237, 'none', JF, 5)
    for i, b in enumerate(range(0, 360, 15)):
        u, v = S(math.radians(b)), -C(math.radians(b)); q0 = .83 if i % 3 else .74; s += tr(f'M{PX+600*q0*u:.0f} {PY+296*q0*v:.0f}L{PX+579*u:.0f} {PY+286*v:.0f}', JF, 9 if i % 3 else 17)
    if k >= 1: return s
    for i, (a, b) in enumerate(NUI): s = s.replace(f'"{a}"', f'"@{i}"')
    for i, (a, b) in enumerate(NUI): s = s.replace(f'"@{i}"', f'"{teinte(b, a, k)}"')
    return s


KT = 108/880                                                 # le télégramme : dessiné en 880 de large, tenu en 108
def telegramme3(fond_=PAP, dedans='', tampon=True):
    """Le télégramme : le texte sur des bandes blanches collées ; le tampon a bavé, on ne lit pas la date."""
    T = lambda x, y, m, h, c, e=0: f'<text x="{x}" y="{y}" font-family="Liberation Mono" font-weight="bold" font-size="{h}" letter-spacing="{e}" fill="{c}">{m}</text>'
    q = (carre(0, 0, 880, 1222, fond_) if fond_ else '')+dedans+carre(0, 0, 880, 124, BL)+T(50, 82, 'TÉLÉGRAMME', 54, '#fffaf0', 12)+tr('M440 124V1222M0 560H880', '#dcc99a', 4)
    for m, y, d in (('MÈRE DÉCÉDÉE.', 292, -.8), ('ENTERREMENT DEMAIN.', 428, .6)): w = len(m)*39+40; q += g(f'rotate({d} 60 {y})', p(f'M65 {y-58}h{w}v84h{-w}Z', '#cdb988')+p(f'M60 {y-64}h{w}v84h{-w}Z', '#fffaf0')+T(80, y, m, 64, INK))
    if tampon: q += ''.join(el(230+a, 830+b, r, r, 'none', '#5b87bf', e) for a, b, r, e in ((0, 0, 112, 9), (0, 0, 80, 5), (15, 9, 112, 3)))+p(poly(lissage([(170, 802), (230, 784), (302, 806), (310, 850), (250, 872), (182, 860)], 8)), '#8fabcf')+''.join(tr(f'M{120+8*i} {802+26*i}q50 {-14+6*i} 110 0t{104-14*i} {4-6*i}', '#5b87bf', 15-3*i) for i in range(3))
    return g(f'translate(-54 -95) scale({KT:.6f})', q)
TELEGRAMME = lru_cache(None)(telegramme3)
def plan12(t, lui=True):
    k = rampe(1.62, 2.10, t); j = douce(2.60, 4.0, t); th = math.radians(mix(50, -47, j)-1.2*max(0, t-2.35)*(1-j)); s = fond(teinte(BN, teinte(BL, BF, .55*abs(S(th))), k)); r = random.Random(8)
    for i in range(46):
        a = r.choice((2.5, 3, 4)); x, y = r.uniform(0, 1080), r.uniform(0, 330); s += el(x, y, a*(1-k)*(.8+.2*S(3*t+i)), a*(1-k)*(.8+.2*S(3*t+i)), MER) if k < 1 else ''
    y = 540-392*max(0, C(th))**.8; s += el(540+394*S(th), y+230*(1-sort(1.52, 2.5, t)), 112, 112, JA) if t > 1.5 else ''
    s += ville(k); al = 1-rampe(1.36, 1.44, t)
    if al > 0: s += g('translate(-20 0)', p('M817 325H853L905 438H785Z', JA, op=.16*al)+carre(817, 275, 36, 50, teinte('#0b1c36', JA, al))+tr('M835 275V325', JF, 4))
    cal = 1-rampe(3.7, 4.35, t); bal = 1.6*S(2.1*t)*cal; kw = dict(t=t, mar=(16, -346), mav=(MAIN[0], MAIN[1]+bal), tete=-9+2*S(1.7*t), main_av=False); T_ = f'translate(-148 {-504+bal:.1f}) rotate({-9+1.2*S(3.1*t)*cal:.2f})'
    om = homme(vide=INK, **kw)+g(T_, p('M-54 -95H54V55H-54Z', INK)); lv = sort(1.7, 2.5, t); corps_ = homme(**kw)+g(T_, TELEGRAMME())+g(f'translate(0 {bal:.1f})', PINCE)
    if lv > 0: s += g(f'translate({PX} {PY}) scale({PK})', ombre(om, -1.46*S(th)*lv, (.93*C(th))*lv, INK))
    if lui: s += g(f'translate({PX} {PY}) scale({PK})', corps_)
    z = mix(1.16, 1.0, douce(-.3, 2.6, t)); x0, y0 = 540, 560      # tout est centré : le cercle tient dans l'image dès le début
    # la caméra entre dans le mur blanc : il devient la page
    e = 0; z2 = zoom(z+.02*max(0, t-2.6), 9, e); return g(f'translate({mix(x0, 540, e):.1f} {mix(y0, 640, e):.1f}) scale({z2:.4f}) translate({-mix(x0, 540, e):.1f} {-mix(y0, 545, e):.1f})', s)


# ------------------------------------------------------------ 3 : la première phrase ; 4 : vu du ciel
MOTS = [(120, 510, 150, 'Aujourd’hui,', 10, 4.55), (80, 740, 186, 'maman est', 12, 4.83), (70, 1030, 276, 'morte', 18, 5.12)]
MA3 = marche.Marche(6.75, .54, 176, 12)
def plan3(t):
    a = 1-sort(4.40, 5.0, t); mt = 520*douce(7.05, 7.75, t); s = fond(PAP)
    s += g(f'translate(0 {-430*a-mt:.1f})', carre(-200, -900, 1500, 1290, BL)+el(850, 210-14*_f(4.4, 7.4, t), 128, 128, JA)); ciel = 380-430*a-mt
    s += p(f'M-200 {ciel:.0f}Q540 {ciel-40:.0f} 1300 {ciel:.0f}V2000H-200Z', teinte(PAP, CR, sort(4.4, 4.9, t))); lo = .62+.42*rampe(5.9, 7.1, t); sx = .62-.5*rampe(5.9, 7.1, t)
    for i, (x, y, h, m, e, u) in enumerate(MOTS):
        d = sort(u, u+.32, t)*(1+amorti(t-u-.12, .10, 8, 22))-rampe(7.12+.07*i, 7.42+.07*i, t)
        if d <= .01: continue
        T = lambda c: f'<text x="0" y="0" font-family="Liberation Serif, Georgia, serif" font-weight="bold" font-size="{h}" fill="{c}">{m}</text>'
        s += g(f'translate({x} {y})', g(f'matrix(1 0 {sx*d:.3f} {-lo*d:.3f} 0 0)', T(SAB))+g(f'scale(1 {d:.3f})', ''.join(g(f'translate({e*q/6:.1f} {-e*.35*q/6:.1f})', T('#4a4448')) for q in range(6, 0, -1))+T(INK)))
    if t > 5.3:
        y = chute(t-5.34, -300, 1012, 0, 5200, .30); f = 1-rampe(7.26, 7.52, t); q = (1012-y)/1300
        s += el(852-60*q, 1012+30*lo, 46*(1-.4*q)*f, 28*(1-.4*q)*f, SAB)+el(862, y-50, 46*f, 46*f, '#4a4448')+el(852, y-46, 46*f, 46*f, INK)
    x = 966-.27*MA3.bassin(t); c = MA3.corps(t); r_ = rampe(7.15, 7.68, t)
    s += g(f'translate({x:.1f} 1040) scale(.27)', ombre(homme(t=t, allure=c, vide=teinte(SAB, INK, r_)), mix(-sx, -1.3, r_), mix(lo, .55, r_), SAB))+g(f'translate({x:.1f} 1040) scale(.27)', homme(t=t, allure=c, tete=0))
    return s


_C = np.array(lissage([(1500, 230, 1)]+CHEMIN+[(420, 1700, 1)], 40))[40:-90]; _N = np.gradient(_C, axis=0); _N = np.c_[-_N[:, 1], _N[:, 0]]/np.hypot(*_N.T)[:, None]
_D = np.r_[0, np.cumsum(np.hypot(*np.diff(_C, axis=0).T))]; _LG = _D[-1]
def sur(u): return float(np.interp(u, _D, _C[:, 0])), float(np.interp(u, _D, _C[:, 1]))
FILE = marche.Marche(80, .56, 176, 150); FILE2 = marche.Marche(80.2, .60, 170, 150)
def pays(t, large):
    s = carre(-1200, -1200, 3600, 3900, JA); r = random.Random(12)
    for c, d in ((JO, 0), ('#ffc94f', 60)): s += p(poly(lissage([(-1200, 120+d), (300, 60+d), (620, 180+d), (2300, 60+d), (2300, 130+d), (1500, 168+d), (1080, 200+d), (760, 240+d), (280, 170+d), (-1200, 260+d)], 8)), c)
    s += p(poly(lissage([(-60, 700), (120, 640), (200, 760), (150, 940), (-60, 1000)], 8)), JO)+p(poly(lissage([(1140, 960), (960, 1010), (880, 1160), (980, 1300), (1140, 1330)], 8)), JO)
    w = np.interp(np.linspace(0, 1, len(_C)), [0, 1], [26, 92])*large; I = list(range(0, len(_C)-1, 6))+[len(_C)-1]; s += p(L2_chemin(unary_union([os_(tuple(_C[a]), w[a]/2, tuple(_C[b]), w[b]/2) for a, b in zip(I, I[1:])])), CR)
    if large > 1.6: return s
    for i in range(26):
        x, y = r.uniform(20, 1060), r.uniform(120, 1330)
        if np.min(np.hypot(_C[:, 0]-x, _C[:, 1]-y)) > 90: k = .5+y/1500; k *= 1-_f(1, 1.6, large); s += p(poly([(x, y), (x-70*k, y+34*k), (x-52*k, y+44*k), (x+10*k, y+9*k)]), JF)+el(x+1.5*S(2*t+i), y-16*k, 21*k, 25*k, BF)
    return s


U0 = _LG*.43+9*58+190
def plan4(t, tombe=False):
    """tombe : la caméra part du noir de la fosse, au bout de la route."""
    dep = t-7.6; k = douce(7.55, 9.0, t); lg = 1 if tombe else 1+13*(1-douce(7.5, 8.25, t))**2; s = pays(t, lg); q = []
    x, y = sur(_LG*.13); s += carre(x-34, y-66, 74, 26, INK) if lg < 1.6 else ''
    for i in list(range(9))+[99]:
        u = (_LG*.43+i*58 if i < 99 else U0)-42*dep*(1 if i < 99 else .93); x, y = sur(u); x2, _ = sur(u-4); sens = 1 if x2 <= x else -1; h = .075+.052*y/1360
        c = FILE2.corps(t) if i == 99 else FILE.corps(t+.17*i); f = homme(t=t, allure=c, tete=0) if i == 99 else homme(t=t, allure=c, vide=INK)+g('translate(0 -716)', chapeau())
        q.append((y, pose_(x, y, h, f, homme(t=t, allure=c, vide=INK), -1.3, .55, JF, sens), i, (x, y)))
    lui = q[-1][3]
    if lg < 5: s += ''.join(a[1] for a in q if a[2] < 99)+g(f'translate({(q[0][3][0]+sur(_LG*.43-42*dep-64)[0])/2:.2f} {(q[0][3][1]+sur(_LG*.43-42*dep-64)[1])/2-86:.2f}) rotate(7) scale(.15)', cercueil()+tr('M-250 0V150M250 0V150', INK, 30))
    s += q[-1][1]
    if tombe:
        gx, gy = sur(_LG*.13); return g(f'translate(540 640) scale({1+.012*max(0, t-9):.4f}) translate(-540 -640)', g(L1.vers(t, 7.54, 9.05, (56, gx+3, gy-53), (1.0, 540, 640)), s))
    z = zoom(2.56, 1.0, k)*(1-.0*t); cx, cy = mix(966, 540, k), mix(945, 640, k)      # l'homme garde sa place et sa taille à la coupe
    px, py = mix(lui[0], 540, k), mix(lui[1]-37*1.0, 640, k); return g(f'translate({cx:.1f} {cy:.1f}) scale({z*(1+.012*max(0, t-9)):.4f}) translate({-px:.1f} {-py:.1f})', s)


# ------------------------------------------------------------ 5 : il refuse de la voir
D5 = marche.Depart(11.22, .54, 176, 16)
def plan5(t):
    s = fond(BF)+carre(-20, 1000, 1120, 400, BN); a = math.radians(mix(112, 0, rampe(11.65, 12.72, t)**1.15)); xf = 470-320*C(a); d = 320*S(a); xr = min(470, max(150, xf)) if a > .02 else 150; o = (xr-150)/320
    s += carre(126, 236, 368, 764, BL)
    if o > 0:
        s += p(f'M150 1000H{xr:.0f}L{mix(-60, 980, o):.0f} 1400H-120Z', JA)
        s += clip(f'M150 260H{xr:.0f}V1000H150Z', carre(150, 260, 320, 740, CR)+p('M150 260H470L380 300H240Z', PAP)+p('M150 1000L240 880H380L470 1000Z', JO)+p('M150 260L240 300V880L150 1000Z', PAP)+p('M470 260L380 300V880L470 1000Z', SAB)+g('translate(310 868) scale(.13)', cercueil())+tr('M268 868l-8 28M352 868l8 28', INK, 5))
    X = lambda u: mix(470, xf, u); T = lambda u: 260-.20*d*u; B = lambda u: 1000+.28*d*u; q = lambda u, v, y0, y1: poly([(X(u), mix(T(u), B(u), y0)), (X(v), mix(T(v), B(v), y0)), (X(v), mix(T(v), B(v), y1)), (X(u), mix(T(u), B(u), y1))])
    s += p(q(0, 1, 0, 1), BL)+p(q(.16, .84, .05, .42), '#1b5aa6')+p(q(.16, .84, .50, .94), '#1b5aa6')+el(X(.90), mix(T(.9), B(.9), .52), 9, 11, JA)
    lu = 1-rampe(11.65, 12.72, t); c = D5.corps(t); dem = rampe(11.0, 11.36, t); sx = -1 if dem > .5 else 1; l = abs(1-2*dem)*.5+.5; x = 640+.52*D5.bassin(t)
    s += g(f'translate({x:.1f} 1120) scale({sx*l*.52:.4f} .52)', homme(t=t, allure=c))
    s = s.replace('', '', 0); om = ombre(homme(t=t, allure=c, vide=BN), 1.15, .42, 0); return g(f'translate(540 700) scale({1+.02*(t-11):.4f}) translate(-540 -700)', s) if lu <= 0 else g(f'translate(540 700) scale({1+.02*(t-11):.4f}) translate(-540 -700)', s)


# ------------------------------------------------------------ 6 et 7 : la tasse, puis l'inondation ; il reste au sec
def tasse_geante(t, eau_):
    """eau_ : hauteur de l'eau sur la tasse (1500 = pas d'eau)."""
    nv = 26*rampe(14.0, 15.0, t); tu = .55*(t-13)
    s = p('M20 640C40 1080 230 1330 540 1330S1040 1080 1060 640Z', CR)+p('M700 1310C940 1240 1048 1010 1060 640H880C880 960 820 1190 700 1310Z', SAB)+p('M24 760Q540 1010 1056 760L1046 850Q540 1100 36 850Z', JA)
    s += el(540, 640, 520, 176, CR)+el(540, 650, 486, 154, SAB)+clip('M54 650a486 154 0 1 0 972 0a486 154 0 1 0 -972 0Z', el(540, 650+nv, 482, 152, '#b98238')+''.join(ruban([(540+(18+430*u**.9)*C(6.6*u*math.pi*.62+.6+f-tu), 654+nv+(8+126*u**.9)*S(6.6*u*math.pi*.62+.6+f-tu)) for u in np.linspace(0, 1, 80)], 8, w, c) for f, w, c in ((0, 44, '#f0d6a4'), (3.0, 26, '#dcae66'))))
    b = rampe(13.05, 13.4, t)*(1-rampe(13.75, 14.1, t)); m = (mix(-116, -66, b), mix(-520, -560, b)); jx = 7*S(3.2*t)
    s += g('translate(842 536) scale(.62)', el(-150, 176+nv, 90, 18, '#8f6224')+g(f'rotate({1.2*S(1.6*t):.2f})', assis_(m, (40, -346)))+g(f'translate({m[0]-30:.0f} {m[1]+306:.0f}) rotate(180)', cigarette(t, 100)))
    s += fumee(842+.62*(m[0]-125), 536+.62*(m[1]+300), t, 330, CR, 1.4)
    if eau_ < 1400:
        w = lambda d: 'M-60 '+f'{eau_+d:.0f}'+''.join(f'Q{x+45} {eau_+d+(-16 if (x//90) % 2 else 16)*C(2.4*t):.0f} {x+90} {eau_+d:.0f}' for x in range(-60, 1140, 90))+'V1500H-60Z'
        s = clip(f'M-400 -900H1500V{eau_:.0f}H-400Z', s)+el(540, eau_, 505*math.sqrt(max(.05, 1-((eau_-640)/720)**2)), 40, 'none', MER, 14)
    return s


PLEUR = [(150, 640, .95, 0), (330, 520, .72, 1), (850, 500, .72, 2), (120, 1000, 1.35, 3), (930, 960, 1.3, 4), (560, 450, .6, 5), (720, 1190, 1.6, 6), (330, 1230, 1.65, 7)]
def pleureur(x, y, k, i, t):
    b = 5*S(2.2*t+i); f = abs(S(3.4*t+i))*5; q = dos(0, -70+b, 1.0, INK, INK, (JA, CR, BL)[i % 3] if i % 4 != 1 else None)
    if i % 4 == 1: q += p(poly(lissage([(-30, -92+b), (0, -118+b), (30, -92+b), (34, -54+b), (22, -44+b, 1), (0, -66+b), (-22, -44+b, 1), (-34, -54+b)], 6)), JF)
    q = g(f'rotate({5*S(1.7*t+i):.1f})', q)
    for sg in (-1, 1):
        for j in range(3): v = (t*1.4+i*.37+j/3+.15*sg) % 1; q += goutte(sg*(11+6*v), -76+b+76*v, 6.5, MER)
    q = clip('M-160 -260H160V0H-160Z', q); r = (t*.8+i*.3) % 1
    return g(f'translate({x} {y}) scale({k})', q+el(0, 0, 58, 11, 'none', MER, 6)+el(0, 2, 58+50*r, 11+10*r, 'none', '#4a8ad6', 5*(1-r)+.5))


def plan67(t):
    k = douce(15.12, 16.05, t); z = zoom(1.0+.02*(t-13), .36, k); s = fond(BL); e = mix(1500, 1010, rampe(15.10, 15.75, t)); fy = mix(640, 760, k)
    if k > 0:
        r = random.Random(11)
        for i in range(46):
            x, y = r.uniform(-60, 1120), r.uniform(60, 1380); l = r.uniform(50, 120)*k; d = 12*S(1.6*t+i); s += tr(f'M{x+d:.0f} {y:.0f}q{l/4:.0f} -13 {l/2:.0f} 0t{l/2:.0f} 0', BF if i % 3 else '#6f9fd8', 6*k)
    else: s += fumee(250, 470, t, 430, MER, 3.2, .9)+fumee(520, 430, t+1.4, 400, MER, 3.0, .9)
    ap = lambda i: sort(15.30+.05*i, 15.85+.05*i, t)
    G = [(y, g(f'translate(540 760) scale({mix(2.3, 1, ap(i)):.3f}) translate(-540 -760)', pleureur(x, y, kk, i, t))) for x, y, kk, i in PLEUR if ap(i) > 0]
    cx = 880-14*(t-15.3); G.append((742, g(f'translate({mix(1500, cx, ap(2)):.0f} {742+7*S(1.8*t):.0f}) rotate({-6+3*S(1.5*t):.1f}) scale(.36)', clip('M-520 -260H520V-34H-520Z', cercueil()+tr('M-60 -214V-300M-90 -272H-30', JA, 14))+el(0, -34, 500, 26, 'none', MER, 13)))) if ap(2) > 0 else None
    ta = g(f'translate({540 if k < 1e-6 else mix(540, 470, k):.1f} {fy+6*S(1.9*t)*k:.1f}) rotate({2.2*S(1.5*t)*k:.2f}) scale({z:.4f}) translate(-540 -640)', tasse_geante(t, e)); G.append((900, ta))
    s += ''.join(q for _, q in sorted(G, key=lambda q: q[0]))
    u = douce(16.18, 16.98, t)                                  # la caméra s'en va sur l'eau : c'est déjà la mer du lendemain
    return s if u <= 0 else (g(f'translate({700*u:.0f} {1050*u:.0f})', s.replace(fond(BL), carre(-1000, -1600, 2200, 3100, BL), 1))+(g(f'translate({-700*(1-u):.0f} {-1050*(1-u):.0f})', L1.plan89(t)) if u > 0 else ''))


# ------------------------------------------------------------ 15 : la poignée de main ; la lampe devient le soleil
def lampe15(t): return 300+18*S(2.1*t), 214+3*C(2.1*t)
PAN = 1500                                                   # 15 → 16 : la caméra descend d'un étage, d'un seul mouvement
def pan15(t): return douce(34.95, 36.50, t)
M15 = marche.Marche(32.98, .50, 172, 9)                       # il entre dans la pièce et s'arrête devant Raymond
def plan15(t, vr=BF, pr=None, fil=True):
    """vr, pr : couleur et pose de l'ombre de Raymond pendant le raccord 14 → 15 ; fil : le fil de la lampe."""
    dn = -PAN*pan15(t); a = rampe(32.12, 32.60, t); b = rampe(32.78, 33.28, t); sc = -34*S(11.5*(t-33.32))*math.exp(-1.5*(t-33.32)) if t > 33.32 else 0; lx, ly = lampe15(t)
    mr = (mix(-10, -150, a), mix(-340, -440, a)+sc); mm = (mix(-10, -150, b), mix(-340, -440, b)+sc); k = .40; X = 262; d = 150*k+4; K = 1.06; ox = 388-(lx-300)*.7
    mx = M15.bassin(t); cm = M15.corps(t); ba = rampe(32.70, 32.95, t); lu = lambda pn, v=None: homme(t=t, vide=v, allure=(cm[0], cm[1], cm[2], (mix(cm[3][0], mm[0], ba), mix(cm[3][1], mm[1], ba)), cm[4], pn)); S1 = lambda m, pn, v=None: homme(t=t, mav=m, mar=(16, -340), vide=v, tete=pn)
    hs = -10*S(math.pi*_f(34.95, 35.3, t))
    s = g(f'translate(0 {dn:.1f})', carre(-900, -2900, 3000, 4000, PAP)+p('M-900 -2900H1222L330 960H-900Z', CR)+carre(-900, 980, 3000, 440 if fil else 1400, JF)+carre(-900, 980, 3000, 18, INK))
    # une poignée de main, du début à la fin : Raymond tend la main, Meursault la prend, ils la secouent, ils ne la lâchent pas
    o = g(f'translate({X+ox+150*K:.1f} 980) scale({K})', (homme(t=t, vide=vr, **pr) if pr else S1(mr, 2*S(2*t), vr)))+g(f'translate({X+ox-150*K+mx*K:.1f} 980) scale({-K} {K})', lu(3*S(1.6*t), BF))
    q = o+el(X, 1062, 170, 16, JF)+g(f'translate({X+d} 1060) scale({k})', teinter(S1(mr, 2*S(2*t)), [(BL, JO), (BF, JF), ('#1b2f52', '#3a2a1c')]))+g(f'translate({X-d+mx*k:.1f} 1060) scale({-k} {k})', lu(3*S(1.6*t)+8*S(math.pi*_f(34.3, 34.9, t))))
    s += g(f'translate(0 {dn:.1f})', q); u = pan15(t); R = mix(104, 300, u); x, y = mix(lx, 470, u), mix(ly, 326, u)
    if u < 1 and fil: s += tr(f'M300 {-60+dn:.1f}L{lx:.1f} {ly-100+dn:.1f}', INK, 8)
    return s, (x, y, R, R)


def plan1516(t):
    s, sol = plan15(t)
    u = pan15(t); dy = PAN*(1-u)
    if u <= 0: return s+el(*sol, JA)
    return L2.plage(t, 1., dy, sol)+s+clip(f'M-60 -60H1160V{max(-59, 1420-PAN*u):.1f}H-60Z', el(*sol, JA))      # la salle passe devant la plage, le soleil reste


# ------------------------------------------------------------ 22 : l'escalier
ROUGE = INK                          # la robe du président et du procureur
def RB(t): return teinte(INK, ROUGE, rampe(54.16, 54.62, t))
# trois juges, comme dans le roman ; les cinq trous s'y rejoignent, deux par deux sur les côtés
P22 = [(540, 440-235*.72, .72), (672, 440-235*.60, .60), (408, 440-235*.60, .60)]
VERS = [0, 1, 2, 1, 2]
def juge(i, op=1):
    x, y, k = P22[i]; r = ROUGE if i == 0 else INK
    return clip('M-200 34H200V400H-200Z', p(poly(JP), teinte(INK, r, op)))+clip('M-200 -200H200V35H-200Z', p(poly(JP), INK))+p('M-13 50H13L23 142H-23Z', CR, op=op)+p('M-50 -84H50V-68H-50Z', JA, op=op)
JP = [(q[0], min(q[1], 225)) for q in lissage(JUGE, 6)]       # coupés au pupitre
@lru_cache(None)
def _f22(i): x, y, k = P22[VERS[i]]; return L2._formes(i)[0], contour([(x+k*u, y+k*v) for u, v in JP], 90)
@lru_cache(None)
def marches():
    N = 15; s = ''
    for i in range(N, -1, -1):
        u = i/N; y = mix(1060, 440, u**.80); w = mix(640, 215, u**.80); s += p(f'M{540-w:.0f} {y:.0f}H{540+w:.0f}V1400H{540-w:.0f}Z', BL if i % 2 else '#1a5fab')+p(f'M{540-w:.0f} {y:.0f}H{540+w:.0f}V{y+7:.0f}H{540-w:.0f}Z', '#5b97de')
    return s


def plan22(t):
    k = _f(47.60, 48.35, t); s = fond(teinte(NUIT, BF, k)); u = rampe(0, 1, k); X, Y, R = 540, mix(440, 330, u), mix(388, 300, u); s += el(X, Y, R, R, JA); b = 1000*(1-sort(.2, 1, k))
    s += g(f'translate(0 {b:.0f})', marches()+p('M-20 1052H1100V1500H-20Z', BN))
    for i in (3, 4, 1, 2, 0):
        A, B = _f22(i); A = np.c_[X+A[:, 0]*R/1000, Y+A[:, 1]*R/1000]; v = rampe(.10+.05*i, .75+.05*i, k); s += p(poly(A*(1-v)+(B+[0, 3*S(1.9*t+VERS[i]*1.7)*k])*v), INK) if v < 1 else ''
    for i in (1, 2, 0):
        v = rampe(.10+.05*(i+2*(i > 0)), .75+.05*(i+2*(i > 0)), k)
        if v > .95: x, y, kk = P22[i]; s += g(f'translate({x} {y+3*S(1.9*t+i*1.7)*k:.1f}) scale({kk})', juge(i, rampe(.95, 1, v)))
    s += g(f'translate(0 {b:.0f})', carre(330, 418, 420, 34, INK)+carre(330, 418, 420, 6, JA))
    if k < 1: s += g(f'translate(0 {1100*rampe(0, .8, k)**1.5:.0f})', sol21(t))
    l = rampe(48.30, 48.55, t)
    if k >= .9:
        s += el(540, 1262, 210*l, 50*l, JA); m = homme(t=t, tete=8+3*S(1.5*t)); s += g('translate(540 1262) scale(.27)', ombre(homme(t=t, vide=INK), .5+.1*S(t), .22*l+.001, INK)+m)
        v = rampe(48.85, 49.85, t); s += g('translate(960 1130) scale(.27)', homme(t=t, vide=teinte('#f7ecd2', BN, v)))
        for i in range(4):
            for sg in (-1, 1): s += g(f'translate({540+sg*(330+i*92)+3*S(2*t+i+sg)*1.0:.1f} {1150+i*26}) scale({1.0+.12*i})', p(poly(lissage([(-40, 200, 1), (-40, 44), (-20, 18), (20, 18), (40, 44), (40, 200, 1)], 6)), '#07111f')+el(sg*-6*rampe(48.3, 48.7, t), -8, 22, 27, '#07111f'))
    z = mix(1.0, 1.045, _f(48.3, 50.3, t)); return g(f'translate(540 1262) scale({z:.4f}) translate(-540 -1262)', s)


# ------------------------------------------------------------ 23 : la balance ; 24 : la montagne et la tombe
CH = [(50.92, 'c'), (51.98, 'g'), (52.92, 't'), (53.96, 'h')]; AN = [-13, -4, 3, 9.5, 20]
CX, CY, LB = 540, 330, 372
def angle(t):
    a = AN[0]
    for (u, _), x, y in zip(CH, AN, AN[1:]): a += (y-x)*(sort(u, u+.30, t))+amorti(t-u, 4.2, 4.5, 15)
    return math.radians(a+.8*S(2.3*t))
def robe():
    """Le procureur : buste, manches, tête, en un seul contour."""
    c = lissage([(540, 96), (470, 130), (380, 220), (250, 250), (60, 214, 1), (-40, 240, 1), (-40, 470, 1), (120, 440), (260, 430), (300, 560), (250, 760, 1), (830, 760, 1), (780, 560), (820, 430), (960, 440), (1120, 470, 1), (1120, 240, 1), (1020, 214, 1), (830, 250), (700, 220), (610, 130)], 8)
    h = [(540+.92*x, 88+.92*y) for x, y in lissage(JUGE[:8]+JUGE[13:], 6)]
    return anneau(unary_union([Poly_([(x, y+66) for x, y in c]).buffer(0), Poly_([(x, y+66) for x, y in h]).buffer(0)]).buffer(2))
ROBE = [(540, 96), (470, 130), (380, 220), (250, 250), (60, 214, 1), (-40, 240, 1), (-40, 470, 1), (120, 440), (260, 430), (300, 560), (250, 760, 1), (830, 760, 1), (780, 560), (820, 430), (960, 440), (1120, 470, 1), (1120, 240, 1), (1020, 214, 1), (830, 250), (700, 220), (610, 130)]
def mue(k, a):
    """k : 0 = la balance, 1 = la robe. Le mât s'élargit en buste, le fléau s'épaissit en manches, la tête sort du pivot."""
    y = lambda x, d: CY-(x-CX)*math.tan(a*(1-min(1, 1.6*k)))+d; g0, d0 = CX-LB*C(a), CX+LB*C(a)
    B = [(540, y(540, -16)), (515, y(515, -13)), (450, y(450, -13)), (350, y(350, -13)), (250, y(250, -13)), (g0, y(g0, -13)), (g0, y(g0, 13)), (300, y(300, 13)), (518, y(518, 13)), (508, 700), (496, 1160), (584, 1160), (572, 700), (562, y(562, 13)), (780, y(780, 13)), (d0, y(d0, 13)), (d0, y(d0, -13)), (830, y(830, -13)), (730, y(730, -13)), (630, y(630, -13)), (565, y(565, -13))]
    P = lissage([(mix(b[0], r[0], k), mix(b[1], r[1]+66, k))+tuple(r[2:]) for b, r in zip(B, ROBE)], 8); h = sort(.30, 1, k)
    return P, [(540+.92*x*h, mix(mix(330, 162, k), 154, h)+.92*(y_*h)) for x, y_ in lissage(JUGE[:8]+JUGE[13:], 6)]


def fleau(a):
    gx, gy, dx, dy = CX-LB*C(a), CY+LB*S(a), CX+LB*C(a), CY-LB*S(a); n = (S(a)*13, C(a)*13)
    return (gx, gy, dx, dy), unary_union([Poly_([(518, 330), (562, 330), (584, 1160), (496, 1160)]), Poly_([(390, 1160), (470, 1110), (610, 1110), (690, 1160)]), Poly_([(gx-n[0], gy-n[1]), (dx-n[0], dy-n[1]), (dx+n[0], dy+n[1]), (gx+n[0], gy+n[1])]).buffer(2), Poly_([(CX+36*C(w), CY+36*S(w)) for w in np.linspace(0, 6.2, 24)])])


def poids(n, t, gx, yg):
    u = dict((b, a) for a, b in CH)[n]; v = t-u
    if v < -.36: return ''
    h = -(-v/.36)**2*1100*1.0 if v < 0 else 0; rb = -abs(amorti(v, 26, 8, 17)) if v > 0 else 0; dy = h+rb
    if n == 'c': return g(f'translate({gx-10:.0f} {yg+dy:.0f}) scale(.30)', cercueil())
    if n == 't': return g(f'translate({gx-64:.0f} {yg-64+dy:.0f}) rotate({12*(v < 0)}) scale(.26)', bol(t))+(fumee(gx-64, yg-176, t, 90, CR, .8) if v > 0 else '')
    if n == 'h': return g(f'translate({gx+58:.0f} {yg-62+dy:.0f}) rotate({-6-60*max(0, -v/.36):.0f}) scale(.86)', chapeau())
    return g(f'translate({gx-10:.0f} {yg-76+dy:.0f}) rotate({-24+200*max(0, -v/.36):.0f}) scale(.34)', cigarette(t))+(fumee(gx+84, yg-120, t, 200, CR, .8) if v > 0 else '')


def plan23(t):
    ou = rampe(50.02, 50.42, t); fin = rampe(54.12, 54.55, t); a = angle(min(t, 54.6)); s = fond(JA if ou >= 1 else BF)
    if ou < 1: s = plan22(min(t, 50.22)); s += el(540, 330, zoom(300, 1300, ou), zoom(300, 1300, ou), JA)+g(f'translate(0 {1500*ou**2:.0f})', ''.join(g(f'translate({x} {y+3*S(1.9*t+i*1.7):.1f}) scale({kk})', juge(i)) for i, (x, y, kk) in list(enumerate(P22))[::-1])+carre(330, 418, 420, 34, INK)+carre(330, 418, 420, 6, JA))
    s += el(540, 330, 250*sort(50.15, 50.6, t), 250*sort(50.15, 50.6, t), '#ffc94f'); m = 1300*(1-sort(50.12, 50.62, t)); ch = 1500*fin**2
    (gx, gy, dx, dy), F = fleau(a); yg, yd = gy+330, dy+330
    q = carre(-20, 1150, 1120, 400, BL)+carre(-20, 1150, 1120, 12, PAP); x0 = 176; mm = homme(t=t, tete=8+10*rampe(50.9, 54, t)); q += g(f'translate({x0} 1206) scale(-.25 .25)', ombre(homme(t=t, vide=INK), .35, .6, INK)+mm)
    w = 2.2*S(2.6*t); pl = g(f'rotate({w:.2f} {gx:.0f} {gy:.0f})', poids('c', t, gx, yg)+poids('t', t, gx, yg)+poids('h', t, gx, yg)+poids('g', t, gx, yg)+plateau(gx, yg))+g(f'rotate({-w:.2f} {dx:.0f} {dy:.0f})', g(f'translate({dx-10:.0f} {yd-2:.0f}) scale(.46)', gisant(CR))+g(f'translate({dx+62:.0f} {yd-66:.0f}) rotate(8)', revolver())+plateau(dx, yd))
    return s+g(f'translate(0 {m:.0f})', g(f'translate(0 {ch:.0f})', q)+('' if t > 54.12 else p(poly(anneau(F)), INK))+g(f'translate(0 {ch:.0f})', pl)+el(CX, CY, 15*(1-fin), 15*(1-fin), CR))


TOMBE = 56.20
HEX3 = [(-190, 0), (-330, -760), (-200, -1010), (200, -1010), (330, -760), (190, 0)]
def plaide(t):
    """Le procureur plaide : (bras gauche, bras droit) levés en pixels, inclinaison en degrés. Calé sur la voix."""
    v = rampe(54.75, 55.2, t); g_ = 150*rampe(54.95, 55.45, t)*(1-rampe(56.1, 56.6, t))+26*S(3.1*t)*v; d = 170*rampe(56.15, 56.75, t)*(1-rampe(57.30, 57.46, t))-70*rampe(57.30, 57.46, t)*(1-rampe(58.0, 58.6, t))+26*S(2.7*t+1)*v
    inc = -3.2*rampe(54.95, 55.5, t)+6.2*rampe(56.1, 56.75, t)-3.4*rampe(57.28, 57.48, t)+.9*S(2.2*t)*v; return g_, d, inc
FACE = lissage([(-34, 0, 1), (-60, 150), (-66, 210), (-104, 236), (-138, 330), (-120, 376), (-30, 402), (-24, 420), (-54, 452), (-40, 494), (0, 506), (40, 494), (54, 452), (24, 420), (30, 402), (120, 376), (138, 330), (104, 236), (66, 210), (60, 150), (34, 0, 1)], 8)
def plan24n(t):
    k = douce(54.12, 54.85, t); s = fond(teinte(JA, PAP, k))+el(540, mix(330, 350, k), mix(250, 330, k), mix(250, 330, k), teinte('#ffc94f', JA, k)); b = 14*S(2.6*t)*k
    P, H_ = mue(k, angle(min(t, 54.6))); bg, bd, inc = plaide(t); w = lambda x: max(0, min(1, (abs(x-540)-90)/420))**1.25
    P = [(x, y-(bg if x < 540 else bd)*w(x)) for x, y in P]; jus = f'rotate({inc:.2f} 540 900) translate(0 {b*.5:.1f})'; tet = f'rotate({-1.5*inc+2*S(1.9*t)*k:.2f} 540 200)'; s += g(jus, p(poly(P), RB(t))+g(tet, clip('M300 -200H780V198H300Z', p(poly(H_), INK)) if ROUGE != INK and t > 54.62 else p(poly(H_), INK)))
    if k < 1: s += p('M390 1160Q540 1060 690 1160Z', INK, op=1) if k < .15 else ''
    if t < 54.58: s += clip('M-20 -20H1100V1400H-20Z', _tomber(t))
    r = rampe(54.75, 55.0, t); s += p(f'M-20 {700+1.0*(700*(1-sort(54.45, 55.05, t))):.0f}H-20', INK) if 0 else ''
    if r > 0: s += g(jus, g('translate(0 66)', p('M518 146H562L590 330H490Z', CR, op=r)+tr('M510 210H568M502 262H576', SAB, 6, r))+g(tet, carre(494, 77, 92, 15, JA)))
    up = 760*(1-sort(54.45, 55.05, t)); X, Y = 540, 880; q = p('M-20 700Q540 660 1100 700V1500H-20Z', JA)+p('M-20 700Q540 660 1100 700V712Q540 672 -20 712Z', JO)+grains(-40, 1120, 800, 1390, 36, 4, JO)
    o = sort(55.25, 56.0, t); ba = 1+.015*S(2.2*t)
    if o > 0: q += g(f'translate({X} {Y}) scale({1.12*(.55+.45*o):.3f} {.94*o*ba:.3f})', p(poly(FACE), BF))
    q += g(f'translate({X} {Y}) scale(.25)', homme(t=t, tete=4+3*S(1.4*t))); u = t-TOMBE
    s += g(f'translate(0 {up:.0f})', q); z = 1+.006*max(0, t-54.6); return g(f'translate(560 1150) scale({z:.4f}) translate(-560 -1150)', s)


def _tomber(t):
    """Fin du plan 23 : plateaux, sol et petit homme tombent hors du cadre."""
    ch = 1500*rampe(54.12, 54.55, t)**2; a = angle(t); gx, gy, dx, dy = fleau(a)[0]; yg, yd = gy+330, dy+330
    q = carre(-20, 1150, 1120, 400, BL)+carre(-20, 1150, 1120, 12, PAP)+g('translate(176 1206) scale(-.25 .25)', ombre(homme(t=t, vide=INK), .35, .6, INK)+homme(t=t, tete=18))
    q += ''.join(poids(n, t, gx, yg) for n in 'cthg')+plateau(gx, yg)+g(f'translate({dx-10:.0f} {yd-2:.0f}) scale(.46)', gisant(CR))+g(f'translate({dx+62:.0f} {yd-66:.0f}) rotate(8)', revolver())+plateau(dx, yd)
    return g(f'translate(0 {ch:.0f})', q)


L2.plan24 = plan24n; L2.PAP25 = JA


# ------------------------------------------------------------ 28 → 29 : le paysage devient un œil, la larme c'est lui
def oeil(t):
    k = douce(68.12, 68.85, t); X, Y0, z28 = 700, mix(900, 470, 1)-9*(t-67), 1+.03*(t-65.7)
    s = fond(BL); x, y = mix(400+(700-400)*z28, 540, k), mix(900+(Y0-900)*z28, 460, k); R = mix(270*z28, 262, k)
    ou = sort(.12, .75, k); cl = rampe(69.62, 69.82, t)*.0; HA = [(36, 520, 1), (190, 350), (400, 236), (600, 226), (820, 320), (1044, 500, 1)]; BA = [(860, 650), (640, 724), (420, 716), (200, 640)]
    pl = lambda q: (q[0], mix(690, q[1], ou))+tuple(q[2:]); oe = poly(lissage([pl(q) for q in HA+BA], 14))
    ey = lambda: el(x, y, R, R, JA)+''.join(g(f'translate({x:.0f} {y:.0f}) scale({R/1000:.4f}) translate({mix(TROUS[i][0], 0, k)*1000:.0f} {mix(TROUS[i][1], 0, k)*1000:.0f}) scale({(mix(1, 3.4, k) if i == 0 else max(.001, 1-k*1.25)):.3f}) translate({-TROUS[i][0]*1000:.0f} {-TROUS[i][1]*1000:.0f})', trou(i, 90)) for i in range(5))
    if ou < .93: s += ey()
    if ou > 0: s += clip(oe, carre(-20, -20, 1120, 1420, CR)+ey()+p('M-20 -20H1100V330Q540 90 -20 480Z', BF, op=.22*ou))
    ch = 1100*rampe(0, .75, k)**1.4
    if k < 1:
        m = 26*S(1.5*(t-65.6)); f = lambda d: f'M-40 {930+d+m:.1f}C160 {900+d+m*.8:.1f} 380 {884+d+m:.1f} 600 {900+d+m*1.2:.1f}S960 {868+d+m:.1f} 1140 {850+d+m*.7:.1f}'; v = homme(t=t, vide=PAP)
        s += g(f'translate(0 {ch:.0f})', g(f'translate(400 900) scale({z28:.4f}) translate(-400 -900)', p('M-60 690H1140V1000H-60Z', BF)+vagues(t, 700, 880)+p(f(0)+'V1700H-40Z', JF)+p(f(26-m*.3)+'V1700H-40Z', JA)+tr(f(0), CR, 18)+grains(-60, 1140, 1010, 1400, 34, 6, JO)+pose_(300, 1030, .44, v, v, -.62, 1.05*.85, '#fff4d6')))
    if ou > 0:
        s += p(poly(lissage([pl(q) for q in [(20, 530, 1), (186, 336), (396, 216), (604, 204), (830, 300), (1062, 508, 1), (822, 338), (600, 250), (404, 258), (200, 372)]], 12)), INK)
        for i, cx in enumerate((130, 270, 430, 600, 770, 920)):
            cy = mix(690, np.interp(cx, [130, 270, 430, 600, 770, 920], [400, 284, 212, 206, 268, 380]), ou); c = sort(.55+.04*i, .95, k); s += g(f'translate({cx} {cy+14:.0f}) rotate({(cx-540)*.075+1.5*S(2.4*t+i):.1f}) scale({c:.3f})', p(poly(lissage([(-15, 0, 1), (-24, -60), (-13, -130), (0, -178-20*(i % 2), 1), (13, -130), (24, -60), (15, 0, 1)], 6)), INK)) if c > 0 else ''
    f = sort(68.88, 69.28, t); q = rampe(68.95, 69.52, t)
    if f > 0: yl = 738+352*f+30*q+75*rampe(69.3, 70.1, t)+8*S(3*t); s += g(f'translate(560 {yl:.0f}) scale({f:.3f})', goutte(0, 0, 172, CR)+g('translate(2 116) scale(.36)', ombre(homme(t=t, vide=SAB), .5, .10, SAB)+homme(t=t, tete=5+3*S(2*t))))
    return s


def episode(t):
    if t < 4.50: return plan12(t)
    if t < 7.70: return plan3(t)
    if t < 11.0: return plan4(t)
    if t < 13.0: return plan5(t)
    if t < 16.98: return plan67(t)
    if t < 32.02: return L1.dessin(t)
    if t < 36.50: return plan1516(t)
    if t < 47.60: return L2.dessin2(t)
    if t < 50.02: return plan22(t)
    if t < 54.12: return plan23(t)
    if t < 58.70: return plan24n(t)
    if t < 68.12: return L2.dessin2(t)
    return oeil(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
