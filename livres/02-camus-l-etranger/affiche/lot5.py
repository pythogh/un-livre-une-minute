"""Livre 2 · 3 (le télégramme s'envole au-dessus de l'histoire), 6 et 7 (la maison pleure, pas lui), 13 → 14 (par la fenêtre), et l'ordre de l'épisode.
PYTHONPATH=outils python3 …/lot5.py [instants…]"""
from lot4 import *
import lot4 as L4
from affiche import _f
OUT = 'out/camus-lot5'


# ------------------------------------------------------------ 3 : le télégramme s'envole, tout est déjà là
T3 = 4.08
Y4 = sur(U0)[1]; K4 = (.075+.052*Y4/1360)*2.56
def lui4(t): c = FILE2.corps(t); return g('translate(966 1040) scale(%.4f)' % K4, ombre(homme(t=t, allure=c, vide=INK), -1.3, .55, INK)+homme(t=t, allure=c, tete=0))


def defile(t):
    """Avancée de la caméra : départ et arrivée doux, vitesse constante entre les deux."""
    V, a, b = 740, 4.15, 7.60; e = .55; u = t-a
    if u <= 0: return 0
    if u < e: return V*u*u/(2*e)
    if t < b-e: return V*(u-e/2)
    w = min(e, t-(b-e)); return V*(b-e-a-e/2)+V*(w-w*w/(2*e))


@lru_cache(None)
def tribune():
    s = teinter(marches(), [(BL, PAP), ('#1a5fab', CR), ('#5b97de', SAB)]); s = clip('M-200 0H1300V1062H-200Z', s)
    return s+carre(330, 418, 420, 34, INK)+carre(330, 418, 420, 6, JA)


def panorama(t):
    X = defile(t); lx = X*.35; s = ''
    s += p(poly(lissage([(-200-lx, 650, 1), (100-lx, 590), (420-lx, 610), (760-lx, 552), (1100-lx, 606), (1500-lx, 566), (1900-lx, 612), (2300-lx, 570), (2900-lx, 650, 1)], 8)), JF)+carre(-40, 638, 1200, 800, JA)
    r = random.Random(17)
    for _ in range(90): x, y = r.uniform(0, 4200), r.uniform(700, 1350); s += tr(f'M{x-X:.0f} {y:.0f}h{60+50*r.random():.0f}', JO, 6) if -120 < x-X < 1120 and x > 1150 else ''
    if X < 1500: s += g(f'translate({-X:.1f} 0)', ville(1)); s += ''
    b = 1330-X
    if b < 1150:                                                # la plage, le rocher, la silhouette vide
        m = 7*S(1.9*t); s += p(f'M{b:.0f} 638H{b+1000:.0f}C{b+900:.0f} {760+m:.0f} {b+760:.0f} {842+m:.0f} {b+520:.0f} {838+m:.0f}S{b+110:.0f} {770+m:.0f} {b:.0f} 638Z', BF)+tr(f'M{b:.0f} 638C{b+110:.0f} {770+m:.0f} {b+280:.0f} {838+m:.0f} {b+520:.0f} {838+m:.0f}S{b+900:.0f} {760+m:.0f} {b+1000:.0f} 638', CR, 14)
        s += clip(f'M{b+130:.0f} 640H{b+860:.0f}L{b+700:.0f} 800H{b+280:.0f}Z', g(f'translate({b:.0f} 0)', vagues(t, 640, 800)))
        s += g(f'translate({b+70:.0f} 190) scale(.68 .72)', rocher())+p(f'M{b+468:.0f} 928L{b+960:.0f} 930L{b+900:.0f} 990C{b+720:.0f} 1000 {b+560:.0f} 970 {b+468:.0f} 928Z', JF)
        v = homme(t=t, vide=PAP); s += pose_(b+520, 985, .33, v, v, .5, .7, PAP)
    c = 2520-X
    if c < 1500:                                                # le tribunal
        s += p(f'M{c-430:.0f} 1000L{c+430:.0f} 1000L{c+700:.0f} 1120L{c-250:.0f} 1120Z', JF)+g(f'translate({c-.68*540:.1f} {1000-.68*1062:.1f}) scale(.68)', ''.join(g(f'translate({x} {y+3*S(1.9*t+i):.1f}) scale({kk})', p(poly(JP), INK)+p('M-13 50H13L23 142H-23Z', CR)+p('M-50 -84H50V-68H-50Z', JA)) for i, (x, y, kk) in list(enumerate(P22))[::-1])+tribune())
    d = 3080-X
    if d < 1300:                                                # la prison
        s += p(f'M{d+190:.0f} 1050L{d+520:.0f} 1160H{d+100:.0f}L{d-190:.0f} 1050Z', JF)+carre(d-190, 330, 380, 720, BN)+carre(d+100, 330, 90, 720, '#071223')+p(f'M{d-206:.0f} 330'+''.join(f'V{290}H{d-206+41.2*(i*2+1):.0f}V330H{d-206+41.2*(i*2+2):.0f}' for i in range(5))+f'V360H{d-206:.0f}Z', BN)
        s += carre(d-120, 480, 150, 130, JA)+''.join(carre(d-120+x, 480, 13, 130, BN) for x in (30, 69, 108))+carre(d-85, 900, 90, 150, '#071223')
        for y in range(420, 1040, 90): s += tr(f'M{d-190:.0f} {y}h40M{d-60:.0f} {y+44}h60M{d+20:.0f} {y}h50', '#17345c', 6)
    return s, X


def papier(t):
    """Transformation du télégramme : (x, y, rotation, échelle, écrasement)."""
    z = 1+.02*(T3-2.6); x0, y0 = 700+(PX-148*PK-700)*z, 560+(PY-504*PK-560)*z; u = t-T3; a = rampe(0, .95, u); w = 1-rampe(6.85, 7.35, t)
    x, y = 540+95*S(2.1*u+.4), 520+80*S(3.0*u+2.2); r = (30*S(2.4*u)+12*S(5.1*u))*w; f = 1-w*a*(.42+.42*S(4.3*u+1.2)); s = 2.0
    x, y, r, s, f = mix(x0, x, a), mix(y0, y, a)-120*S(math.pi*min(1, u/.95)), mix(-9, r, a), mix(PK*z, s, a), mix(1, f, a)
    k = _f(6.95, 7.70, t); k = k**1.6; s2 = zoom(s, 50, k); g_ = 1-(1/s2-1/50)/(1/s-1/50) if k > 0 else 0          # il vient vers nous jusqu'à remplir l'image
    fx, fy = 28*g_, 50*g_; return mix(x, 540, k), mix(y, 640, k), r*(1-k), s2, f, fx, fy


def plan3n(t):
    z = 1+.02*(T3-2.6)*(1-rampe(4.1, 5.0, t)); j = 1; th = math.radians(-47); pan, X = panorama(t); s = fond(teinte(BL, BF, .55*abs(S(th))*(1-rampe(4.2, 5.4, t))))
    sx, sy = 540+394*S(th), 540-392*C(th)**.8; k = rampe(4.3, 6.2, t); s += el(mix(sx, 330, k), mix(sy, 236, k), mix(112, 150, k), mix(112, 150, k), JA)+pan
    if X < 1100:
        b = rampe(4.10, 4.5, t); kw = dict(t=t, mar=(16, -346), mav=(mix(MAIN[0], -10, b)-60*S(math.pi*b), mix(MAIN[1], -338, b)-90*S(math.pi*b)), tete=-9+14*S(math.pi*_f(4.1, 5.2, t)))
        s += g(f'translate({PX-X:.1f} {PY}) scale({PK})', ombre(homme(vide=INK, **kw), -1.46*S(th), .93*C(th), INK)+homme(**kw))
    x, y, r, e, f, fx, fy = papier(t)
    if t < 7.2: hs = 1080-20*S(3*t); s += el(x+60, hs, 30*e*(1-_f(6.9, 7.2, t)), 9*e*(1-_f(6.9, 7.2, t)), JF, op=.9*rampe(4.3, 4.8, t))
    T = lambda a, b, c, d, h, i, l: f'translate({a:.2f} {b:.2f}) rotate({c:.2f}) scale({d:.4f} {d*h:.4f}) translate({-i:.3f} {-l:.3f})'
    pap = telegramme() if t < 7.62 else p('M-54 -68H54V68H-54Z', CR)
    # il est déjà imprimé sur le papier, tout petit : il gardera sa place au plan 4
    X_, Y_, r_, e_, f_, i_, l_ = papier(7.70); lui_ = g(f'translate({i_} {l_}) scale({1/e_:.6f}) translate({-X_} {-Y_})', lui4(t))
    return g(f'translate(700 560) scale({z:.4f}) translate(-700 -560)', s)+g(T(x, y, r, e, f, fx, fy), g('translate(5 7)', p('M-54 -68H54V68H-54Z', JF)) if e < 6 else '')+g(T(x, y, r, e, f, fx, fy), pap+lui_)


# ------------------------------------------------------------ 6 et 7 : la même porte, la maison entière ; elle pleure, pas lui
def fenetre(x, y, t, i):
    w, h = 210, 200; b = 8*S(1.6*t+i); arc = f'M{x-w} {y+h}V{y-40}A{w} {w} 0 0 1 {x+w} {y-40}V{y+h}Z'; pl = .5+.5*rampe(15.05, 15.35, t)
    s = p(f'M{x-w-34} {y+h+24}V{y-40}A{w+34} {w+34} 0 0 1 {x+w+34} {y-40}V{y+h+24}Z', BL)+p(arc, JA)
    s += clip(arc, g(f'translate({x+10*S(.9*t+i):.0f} {y+70+b:.0f}) scale(2.0)', dos(0, 0, 1, INK, INK, CR if i else JF))+carre(x-w-10, y-h-120, 2*w+20, 90+70*pl, '#1b5aa6')+''.join(tr(f'M{x-w} {y-h-110+q*26}H{x+w}', BF, 7) for q in range(int((90+70*pl)/26))))
    return s+carre(x-w-60, y+h+14, 2*w+120, 34, '#4a8ad6')


def larmes(x, y, t, i):
    """Un flot qui sort de la fenêtre et descend le mur."""
    s = ''
    for d, l, u0, q in ((-70, 46, 15.24, 0), (52, 64, 15.30, 1), (-6, 34, 15.44, 2)):
        f = _f(u0+.05*i, u0+.55+.05*i, t)
        if f <= 0: continue
        y1 = mix(y+40, 1010, f**1.5); n = 24; A, B = [], []
        for j in range(n+1): v = j/n; yy = mix(y+30, y1, v); o = 9*S(yy/60-7*t+q); w = l*(.62+.38*S(yy/110-9*t+2*q)*.5+.2*v)*(1 if v < .93 else 1.25); A.append((x+d+o-w/1.6, yy)); B.append((x+d+o+w/1.6, yy))
        s += p(poly(A+B[::-1]), '#4a8ad6')+el(x+d+9*S(y1/60-7*t+q), y1, l*.86, l*.86*(1 if f < 1 else .3), '#4a8ad6')+tr('M'+'L'.join(f'{a[0]+l*.35:.0f} {a[1]:.0f}' for a in A[2:-3]), MER, 9)
    return s


def maison(t):
    s = p('M-640 1000V-900H1260V1000Z', BF)+p('M900 1000V-900H1260V1000Z', '#123f75')
    for x, y in ((-560, 620), (-420, 100), (690, -80), (1020, 520), (-80, -720), (760, -640), (-520, -560), (1080, -300)): s += tr(f'M{x} {y}h110M{x+60} {y+46}h100', '#1b5296', 11)
    s += p('M-780 -860L310 -1480L1400 -860V-800H-780Z', '#081528')+p('M-780 -860L310 -1480L1400 -860L1330 -860L310 -1430L-710 -860Z', BL)+carre(860, -1420, 170, 360, '#081528')+carre(840, -1440, 210, 50, BL)
    for i, x in enumerate((-330, 950)): s += fenetre(x, -390, t, i)
    s += carre(126, 236, 368, 764, BL)+carre(150, 260, 320, 740, BL)+carre(201, 297, 218, 274, '#1b5aa6')+carre(201, 630, 218, 326, '#1b5aa6')+el(182, 645, 9, 11, JA)
    return s+p('M90 1000H530V1034H90Z', '#1b3d6b')


def plan67n(t):
    k = douce(13.35, 15.20, t); z = zoom(1.0, .40, k)*(1+.02*max(0, t-15.2)); w = (1/z-1)/(1/.40-1); w = min(1, w); fx, fy = mix(540, 310, w), mix(700, 1000, w); ax, ay = 540, mix(700, 1120, w); s = fond(BN); r = random.Random(31)
    for i in range(60): a = r.choice((2.5, 3, 4, 5)); s += el(r.uniform(0, 1080), r.uniform(0, 700), a*(.75+.25*S(2.6*t+i)), a*(.75+.25*S(2.6*t+i)), MER)
    m = carre(-3000, 1000, 7000, 3000, '#0a1830'); cyp = lambda x, h, l: p(poly(lissage([(x-l*.4, 1010, 1), (x-l, 1000-h*.35), (x-l*.6+14*S(1.2*t), 1000-h*.75), (x+22*S(1.2*t), 1000-h, 1), (x+l*.6+14*S(1.2*t), 1000-h*.75), (x+l, 1000-h*.35), (x+l*.4, 1010, 1)], 8)), '#071223')
    m += cyp(-900, 1100, 130)+cyp(1560, 1350, 150)+cyp(-1130, 760, 100)+maison(t)
    b = rampe(13.95, 14.25, t)*(1-rampe(14.75, 15.05, t)); mv = (mix(-128, -74, b), mix(-452, -566, b)); K = .66; bx, by = 716, 1005; bm = f'translate({bx} {by}) scale({K})'
    bol_ = g(f'translate({mv[0]-34:.0f} {mv[1]+344:.0f}) rotate({22*b:.1f}) scale(-.16 .16)', bol(t))
    m += p('M556 1012H866V1040H556Z', JO)+p('M556 1036H866V1046H556Z', JF)+carre(580, 1046, 26, 96, JF)+carre(816, 1046, 26, 96, JF)+el(711, 1146, 200, 16, '#050d1c')
    m += g(bm, assis_(mv, (20, -346))+bol_+(g('translate(-34 -292) rotate(176) scale(.8)', cigarette(t, 96)) if b < .02 else ''))
    m += fumee(bx-K*112, by-K*300, t, 300, MER, 1.3, .95) if b < .02 else g('translate(800 1004) scale(.55)', cigarette(t, 100))+fumee(853, 998, t, 300, MER, 1.3, .95)
    if t < 13.9 or b >= .02 or t > 15.05: m += fumee(bx+K*(mv[0]-34), by+K*(mv[1]+270), t+1, 90, CR, .8, .8)
    if t > 15.2:
        for i, x in enumerate((-330, 950)): m += larmes(x, -180, t, i)
        fl = rampe(15.72, 16.3, t); m += ''.join(el(x, 1040, 120+700*fl, 26+60*fl, '#4a8ad6')+el(x, 1040, (120+700*fl)*.7, (26+60*fl)*.6, 'none', MER, 8) for x in (-335, 945)) if t > 15.74 else ''
        if t > 15.74: m += g(bm, assis_(mv, (20, -346))+bol_+g('translate(-34 -292) rotate(176) scale(.8)', cigarette(t, 96)))+p('M556 1012H866V1040H556Z', JO)+fumee(bx-K*112, by-K*300, t, 300, MER, 1.3, .95)
    s += g(f'translate({ax} {ay:.1f}) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})', m); v = rampe(16.12, 16.86, t)
    if v > 0:                                                   # l'eau monte : c'est la mer du lendemain
        Y = mix(1420, -90, v); o = lambda d: f'M-40 {Y+d+20*S(4*t):.0f}C120 {Y+d-46:.0f} 260 {Y+d+40:.0f} 420 {Y+d:.0f}S700 {Y+d-44:.0f} 820 {Y+d+10:.0f}S1040 {Y+d+40:.0f} 1120 {Y+d-20:.0f}'
        s += clip(o(0)+'V1500H-40Z', L1.plan89(t))+tr(o(0), CR, 24)
    return s


# ------------------------------------------------------------ 13 → 14 : par la fenêtre
def plan1314(t):
    k = douce(27.98, 29.10, t); x0, y0, x1, y1 = L1.FE; e = 1/3.62; z = zoom(1/e, 1.0, k); w = (e and (1/z-e)/(1-e)); cx, cy = (x0+x1)/2, (y0+y1)/2
    ded = g(f'translate({cx} {cy}) scale({e:.5f}) translate(-540 -680)', carre(-200, -300, 1500, 1900, BL)+L4.plan13(t)) if t < 29.05 else ''
    h = (y1-y0)*(_f(28.50, 28.86, t)**1.7)*(1+min(0, amorti(t-28.86, -.05, 9, 26))) if t > 28.5 else 0
    cam = f'translate(540 {mix(680, 640, w):.1f}) scale({z*(1+.03*_f(29.3, 32, t)):.4f}) translate({-mix(cx, 540, w):.1f} {-mix(cy, 700, w):.1f})'
    return L1.plan14(t, ded, h, cam)


def episode(t):
    if T3 <= t < 7.70: return plan3n(t)
    if 13.0 <= t < 16.88: return plan67n(t)
    if 27.98 <= t < 32.02: return plan1314(t)
    return L4.episode(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
