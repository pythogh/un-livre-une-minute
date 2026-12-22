"""Livre 2 · 3 (les dominos), 5 à 8 (le cercueil géant), 13 → 14 (le voile, puis le rideau), et l'ordre de l'épisode.
PYTHONPATH=outils python3 …/lot6.py [instants…]"""
from reprises4 import *
import lot5 as L5, lot4 as L4
from affiche import _f
OUT = 'out/camus-lot6'


# ------------------------------------------------------------ 3 : le télégramme est le premier domino
DOM = []
_x, _y, _h = 262, 1204, 112
for _i in range(8): _w = _h*(.60 if _i else 108/136); DOM.append((_x, _y, _w, _h, _h*.13)); _x += (_w*.62 if _i else _w*.80)+_h*.10; _y -= _h*.17+10; _h *= 1.40
T_D = [6.16]
for _i in range(1, 8): T_D.append(T_D[-1]+.105+.012*_i)
U_T = DOM[0][3]/136                                          # taille d'une unité du télégramme quand il est debout
def penche_(i, t): d = .30+.05*i; u = _f(T_D[i], T_D[i]+d, t); return (66-1.5*i)*u**2.1+(amorti(t-T_D[i]-d, 2.2, 9, 24) if u >= 1 else 0)


def plan3d(t):
    s = carre(-1500, -2600, 6000, 6000, JA)+p('M-900 560Q540 520 2600 540V2600H-900Z', JO)+el(250, 260-8*(t-5), 130, 130, CR); v = rampe(5.84, 6.16, t); rv = rampe(6.45, 6.75, t)
    for i in range(7, -1, -1):
        x, y, w, h, e = DOM[i]; a = penche_(i, t); o = max(.25, C(math.radians(a))); s += p(f'M{x:.1f} {y:.1f}H{x+w+h*S(math.radians(a))*.9:.1f}L{x+w+h*.55+h*S(math.radians(a))*.7:.1f} {y+h*.16*o:.1f}L{x+h*.45:.1f} {y+h*.18*o:.1f}Z', JF)
        b = bloc(x, y, w, h, e) if i else bloc(x, y, w, h, e, CR, SAB)+g(f'translate({x+w/2:.2f} {y-h/2:.2f}) scale({U_T:.4f})', telegramme())
        s += g(f'rotate({a:.2f} {x+w:.1f} {y:.1f})', b)
    ap = _f(4.9, 5.2, t); mm = (mix(-24, -150, v)*(1-rv)+-10*rv, mix(-350, -430, v)*(1-rv)-340*rv); kw = dict(t=t, mav=mm, tete=4+5*rampe(6.4, 6.8, t), penche=-5*v*(1-rv))
    s += g('translate(196 1216) scale(-.235 .235)', ombre(homme(vide=INK, **kw), .75, .30, INK)+homme(**kw)); x, y, w, h, e = DOM[0]; z0 = 14/U_T
    X, Y, W, H, _ = DOM[7]; cam = L1.vers(t, 4.40, 6.45, (z0, x+w/2, y-h/2), (.94, 575, 668)) if t < 6.55 else L1.vers(6.55+1.01*_f(6.55, 7.56, t)**1.5, 6.55, 7.56, (.94, 575, 668), (2.3, X+W*.62, Y-H*.40))
    return g(cam, s)


def plan2z(t):
    """Fin du plan 2 : la caméra entre dans le télégramme, qui sera le premier domino."""
    k = douce(3.98, 4.44, t); s = L3.plan12(t); z = 1+.02*max(0, t-2.6); x, y = 700+(PX-148*PK-700)*z, 560+(PY-504*PK-560)*z; Z = zoom(1, 14/(PK*z), k); w = (1-1/Z)/(1-PK*z/14)
    return g(f'translate({mix(540, 540, w):.1f} 640) rotate({9*rampe(0, 1, k):.2f}) scale({Z:.4f}) translate({-mix(540, x, w):.2f} {-mix(640, y, w):.2f})', s)


# ------------------------------------------------------------ 5 : le cercueil, haut comme une tour ; il tombe
XC, YC, KC = 540, 1100, .98
def tombe_(pts, a):
    """Perspective : la dalle bascule vers nous de a degrés. Œil à 400 du sol, à 1500 de distance."""
    c, s_ = C(math.radians(a)), S(math.radians(a)); R = []
    for x, y in pts: h = -y*KC*c; d = -y*KC*s_; f = 1500/max(120, 1500-d); R.append((XC+x*KC*f, YC-400+(400-h)*f))
    return R


def epais(P, w, a):
    """Trait épais transformé avec la dalle."""
    return p(poly(tombe_(P, a)), JA)


D5b = marche.Depart(11.18, .52, 178, 18)
def plan5c(t):
    s = fond(CR)+el(540, 500-14*(t-11), 400, 400, JA)+carre(-60, 1040, 1300, 900, JO); a = 88*_f(12.36, 12.80, t)**2.3; ch = amorti(t-12.80, 26, 8, 40)
    f = 1-a/88; s += p(f'M350 1100H730L{mix(760, 1100, f):.0f} {mix(1120, 1330, f):.0f}V{mix(1130, 1700, f):.0f}H{mix(340, 420, f):.0f}Z', JF)
    c = D5b.corps(t); x = 800+.24*D5b.bassin(t); sx = 1 if t < 11.12 else -1; M = g(f'translate({x:.1f} 1200)', g(f'scale({.24})', ombre(homme(t=t, allure=c, vide=INK), .6, .5, INK))+g(f'scale({sx*.24} .24)', homme(t=t, allure=c)))
    if a < 1: q = g(f'translate({XC} {YC}) scale({KC})', monolithe())
    else:
        q = p(poly(tombe_([(190, 0), (330, -760), (200, -1010), (262*1.0, -1040), (398, -780), (252, -26)], a*1.0)), '#4a4448') if a < 60 else ''
        q += p(poly(tombe_(HEX, a)), INK)+p(poly(tombe_([(-17, -430), (17, -430), (17, -723), (120, -723), (120, -757), (17, -757), (17, -897), (-17, -897), (-17, -757), (-120, -757), (-120, -723), (-17, -723)], a)), JA)
        i = tombe_([(-160, -34), (-292, -752), (-180, -972), (180, -972), (292, -752), (160, -34)], a); q += tr('M'+'L'.join(f'{u:.1f} {v:.1f}' for u, v in i)+'Z', '#5a5357', 9)
    if 1 <= a < 80: q += ''.join(el(*tombe_([(x, y)], a)[0], 15, 15*C(math.radians(a))+3, JA) for x, y in ((-160, -950), (160, -950), (-288, -756), (288, -756), (-168, -60), (168, -60)))
    s += q+M; k = douce(12.86, 13.12, t); zz = 1+.02*(t-11)
    return g(f'translate(0 {ch:.1f})', g(f'translate(540 {mix(700, 640, k):.1f}) scale({zoom(zz, 9, k):.4f}) translate(-540 {-mix(700, 1230, k):.1f})', s))


# ------------------------------------------------------------ 6 à 8 : la falaise, la pluie de larmes, le plongeon
YM, XM = 676, 778                                            # son siège, au bout du couvercle
def gouttes(t):
    """La pluie : de plus en plus serrée, jamais sur lui."""
    s = ''; r = random.Random(12)
    for i in range(90):
        x, a, u, v = r.uniform(-10, 1090), r.uniform(13, 27), r.random(), r.uniform(1150, 1500); t0 = 15.12+1.05*(i/90)**.8+.0*u; w = t-t0
        if w < 0: continue
        y = (v*w-60*(i > 0)) % 1500-80 if t0+w < 16.70 else 9e3; y = v*w-90-1500*math.floor(max(0, v*w-90)/1500); 
        if abs(x-812) < 112 and y > 60: continue
        lim = 676 if x < 800 else eau_y(t)
        if y < lim-6: s += goutte(x, y, a, MER)+tr(f'M{x-a*.5:.0f} {y:.0f}q{a*.05:.1f} {a*.5:.1f} {a*.42:.1f} {a*.66:.1f}', CR, a*.16)
        elif y < lim+90: q = (y-lim+6)/96; s += tr(f'M{x-a*(.6+2*q):.0f} {lim-26*q:.0f}l{-a*.5:.0f} {-a*.5:.0f}M{x+a*(.6+2*q):.0f} {lim-26*q:.0f}l{a*.5:.0f} {-a*.5:.0f}', MER, 6*(1-q)+1)
    return s


def eau_y(t): return mix(1420, 1075, rampe(15.55, 16.62, t))
def onde(t, y, A=15): return f'M-60 {y:.1f}'+''.join(f'Q{x+50} {y+(A if (i % 2) else -A)*C(2.6*t):.1f} {x+100} {y:.1f}' for i, x in enumerate(range(-60, 1160, 100)))


def plan68(t):
    j = 1 if t >= 16.64 else 0; r = random.Random(3); s = carre(-600, -800, 2600, 3000, teinte(BF, JA, j))
    for i in range(60): a = r.choice((2.5, 3, 4)); x, y = r.uniform(0, 1080), r.uniform(0, 700); s += el(x, y, a*(1-j), a*(1-j), MER) if j < .95 else ''
    s += el(mix(250, 800, j), mix(270, 300, j)-8*(t-13), mix(130, 210, j), mix(130, 210, j), teinte(JA, '#ffd057', j))
    s += carre(-60, 1130, 1300, 800, '#07111f') if t < 16.7 else ''
    cof = couche(900, 1150, 1.06); st = t >= 16.64; q = ''
    b = rampe(13.98, 14.28, t)*(1-rampe(14.92, 15.18, t)); re = rampe(13.80, 14.0, t)*(1-rampe(15.15, 15.35, t)); hc = (mix(150, -60, b), mix(-364, -596, b))
    if not st:
        ta = rampe(13.8, 14.1, t)*(1-rampe(15.0, 15.3, t)); fum = 1 if t > 13.25 else 0; bou = 1.0*S(math.pi*_f(13.2, 13.62, t)); mv = (mix(-104, -132, ta)+30*bou, mix(-556, -430, ta)-44*bou)
        mr = (mix(30, hc[0]-14, re), mix(-346, hc[1]-14, re)); bl = g(f'translate({hc[0]+0:.0f} {hc[1]+322+16:.0f}) rotate({-24*b:.1f}) scale(.17)', bol(t))
        bl = bl if t > 13.74 else ''; m = bl*(b < .02)+assis_(mv, mr)+bl*(b >= .02)+g(f'translate({mv[0]-30:.0f} {mv[1]+306:.0f}) rotate(180)', cigarette(t, 96))
        q += g(f'translate({XM} {YM}) scale(-.40 .40)', m)
        hf = 440*rampe(13.30, 14.0, t); q += fumee(XM+.40*(-mv[0]+118), YM+.40*(mv[1]+300), t, max(2, hf), CR, 1.9*max(.25, hf/440)) if hf > 4 else ''
        q += fumee(XM-.40*hc[0], YM+.40*(hc[1]+262), t+1, 80, CR, .55, rampe(13.75, 14.0, t)) if t > 13.75 else ''
    else:                                                       # le lendemain : debout, il s'élance
        u = _f(17.12, 17.80, t); pr = rampe(16.72, 17.0, t); pl = S(math.pi*_f(16.95, 17.16, t))
        if u <= 0: q += g(f'translate({XM+14} {YM+4+10*pl:.1f}) scale(-.40 {.40*(1-.06*pl):.4f})', homme(t=t, mav=(mix(-10, -36, pr), mix(-338, -780, pr)), mar=(mix(8, 8, pr), mix(-338, -786, pr)), penche=-7*pl, pli_av=1 if pr > .5 else -1, tete=-4))
        elif u < 1:
            x = mix(XM+14, 985, u); y = YM-140*.40/.40*0-(330*u-1.0*0)+0; y = (YM-136)-300*math.sin(math.pi*min(1, u*1.0))*.62+ (1190-(YM-136))*u**2.2; rot = 12+146*rampe(.02, .72, u)
            q += g(f'translate({x:.1f} {y:.1f}) rotate({rot:.1f}) scale(-.40 .40) translate(0 340)', homme(t=t, mav=(-34, -780), mar=(6, -786), pli_av=1, tete=-4))
    s += cof+q
    if t > 15.1 and t < 16.64: s += gouttes(t)
    y = eau_y(t)
    if y < 1400: s += p(onde(t, y)+'V1900H-60Z', BL)+tr(onde(t, y), CR, 12)+''.join(tr(f'M{x+14*S(1.5*t+x)} {y+dy:.0f}q30 -16 60 0t60 0', MER, 8) for x, dy in ((160, 80), (520, 150), (880, 95), (300, 235), (740, 250)))
    v = t-17.76
    if v > 0:                                                   # la gerbe
        for i in range(17): a = math.radians(-160+140*i/16); w = 520+190*S(i*2.3); X, Y = 985+C(a)*w*v*1.1, y+S(a)*w*1.7*v+2300*v*v; s += el(X, Y, 17-6*(i % 3)+4, 17-6*(i % 3)+4, CR) if Y < y+20 else ''
        s += el(985, y+6, 60+420*v, 14+70*v, 'none', CR, 11)
    if t < 13.12: return s
    if t < 13.72: cam = L1.vers(t, 13.10, 13.62, (9.0, 560, 1000), (2.35, 930, 590))
    else: cam = L1.vers(t, 13.70, 14.75, (2.35, 930, 590), (1.0, 540, 680))
    return g(cam, s)


def cercueil_dessus():
    """Le coin du cercueil, vu du ciel, là où il a plongé."""
    return g('translate(70 40) rotate(-52) scale(.62)', g('translate(22 30)', p(poly([(x, y+505) for x, y in HEX]), BF))+p(poly([(x, y+505) for x, y in HEX]), INK)+tr('M0 -375V75M-120 -235H120', JA, 34)+'<path d="M-160 471L-292 -247L-180 -467H180L292 -247L160 471Z" fill="none" stroke="#5a5357" stroke-width="9"/>')


L1.BORD, L1.BORD_ = False, cercueil_dessus()


def plan8b(t):
    """L'écume du plongeon s'ouvre sur la mer vue du ciel."""
    s = plan68(t); k = _f(17.90, 18.36, t); r = 1750*k**1.5
    if k <= 0: return s
    x, y = mix(985, 540, k), mix(1080, 640, k); P = [(x+r*(1+.05*S(7*a+3*t)+.03*S(13*a))*C(a), y+r*(1+.05*S(7*a+3*t)+.03*S(13*a))*S(a)) for a in np.linspace(0, 2*math.pi, 90)]
    return s+p(poly([(x+(u-x)*1.12+0*u, y+(v-y)*1.12) for u, v in P]), CR)+clip(poly(P), L1.plan89(t))


# ------------------------------------------------------------ 13 : le voile ; 14 : le rideau
_HV = [(838, 578, 1), (740, 548), (640, 470), (520, 452), (400, 350), (260, 336), (120, 236), (-60, 210, 1)]; _BV = [(846, 604, 1), (770, 640), (680, 760), (560, 790), (470, 930), (330, 950), (190, 1090), (-60, 1110, 1)]
def _ech(c, n=90): c = lissage(c, 20); u = np.linspace(0, 1, len(c)); w = np.linspace(0, 1, n); return np.c_[np.interp(w, u, [q[0] for q in c]), np.interp(w, u, [q[1] for q in c])]
HV, BV = _ech(_HV), _ech(_BV)
def plan13v(t):
    k = rampe(27.86, 28.34, t)**1.3; w = np.linspace(0, 1, 90); g1 = np.c_[0*w, 34*w*np.sin(9*w-6.5*t)]; g2 = np.c_[0*w, 38*w*np.sin(8*w-6.0*t+1.2)]
    fy, fx, dr = zoom(1, 22, k), 1+1.2*k, np.array([620*k, 60*k]); ra = np.array([842., 591.])      # le vent arrache le voile, qui vient couvrir l'image
    H, B = [ra+dr+(E+g_-ra)*np.array([fx, fy]) for E, g_ in ((HV, g1), (BV, g2))]
    s = fond(BL)+el(250, 250-9*(t-27), 150, 150, JA)+p('M-20 640Q540 590 1100 640V1400H-20Z', JA)+p('M-20 640Q540 590 1100 640V654Q540 604 -20 654Z', JO)
    s += p(f'M838 850C640 {900+16*S(3*t):.0f} 420 960 -40 1000V{1180+20*S(2.6*t):.0f}C300 1130 640 1010 838 850Z', JO); d = 5*S(2.2*t)
    s += g('translate(858 790) scale(.32)', ombre(femme(t, INK), .6, .35, INK)+teinter(femme(t, None, 4+3*S(1.7*t)), [(JA, '#ffffff'), (JO, SAB)]))
    c = M13.corps(t); x = 455+.25*(-1)*(M13.bassin(t)-M13.bassin(26.6)); mr = g(f'translate({x:.1f} 1262) scale(.25)', ombre(homme(t=t, allure=c, vide=INK), .6, .30, INK)+homme(t=t, allure=c)); s += mr
    s += ''.join(p(poly([tuple(H[i]), tuple(H[min(89, i+2)]), tuple(B[min(89, i+2)]), tuple(B[i])]), CR) for i in range(0, 89, 1))
    for f, l in ((.10, 5), (.24, 22), (.38, 7), (.52, 30), (.66, 9), (.80, 26), (.92, 6)): s += ruban([tuple(a) for a in H*(1-f)+B*f+np.c_[0*w, 26*np.sin(9*w+7*f-5.6*t)*w]], 2, l*2, SAB if l < 12 else '#efe3c4')
    if k < .55: s += clip(f'M-20 1100H1100V1400H-20Z', '') if 0 else ''
    return g(L1.vers(t, 26.42, 27.12, (7.0, 210, 700), (1.0, 540, 640)), s)


M13 = marche.Marche(40, .54, 176, 40)
def plan1314v(t):
    """Le voile couvre tout, la lumière s'allume : c'est le rideau de Raymond."""
    lu = rampe(28.33, 28.50, t); x0, y0, x1, y1 = L1.FE; k = douce(28.56, 29.25, t); e = 1/3.9; z = zoom(1/e, 1.0, k); w = (1/z-e)/(1-e); cx, cy = (x0+x1)/2, (y0+y1)/2
    cam = f'translate(540 {mix(680, 640, w):.1f}) scale({z*(1+.03*_f(29.3, 32, t)):.4f}) translate({-mix(cx, 540, w):.1f} {-mix(cy, 700, w):.1f})'; ch = sum(amorti(t-u, 1, 6, 30) for u in L1.COUPS)
    a, b = teinte(CR, teinte(JA, '#ffd15a', max(0, .5*ch)), lu), teinte(SAB, JO, lu); s = L1.plan14(t, None, None, cam, (a, b, lu))
    r = _f(28.22, 28.42, t)                                    # les plis du voile glissent et laissent place à ceux du rideau
    return s if r >= 1 else s+g(f'translate(0 {-1500*r**1.6:.0f})', carre(-40, -60, 1160, 1480, CR)+plan13v(min(t, 28.32)))


def episode(t):
    if 3.98 <= t < 4.42: return plan2z(t)
    if 4.42 <= t < 7.58: return plan3d(t)
    if 7.58 <= t < 11.0: return L3.plan4(t, True)
    if 11.0 <= t < 13.10: return plan5c(t)
    if 13.10 <= t < 18.36: return plan8b(t)
    if 26.50 <= t < 28.22: return plan13v(t)
    if 28.22 <= t < 32.02: return plan1314v(t)
    return L4.episode(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
