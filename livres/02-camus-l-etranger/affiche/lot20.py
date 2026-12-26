"""Livre 2 · mêmes dessins, plus de détails : la ville (1, 2), la campagne et la tombe (4, 5) ; 18 → 19 : un seul zoom, continu.
PYTHONPATH=outils python3 …/lot20.py [début fin | instants…]"""
from lot19 import *
import lot1 as L1, lot19 as L19, lot18 as L18, lot16 as L16, lot11 as L11, lot3 as L3, large as G_
from affiche import _f
OUT = 'out/camus-lot20'
OMB_ = '#d3bd88'
_TT = [0.]


# ------------------------------------------------------------ 1 et 2 : la ville. Seulement les couleurs de L3.NUI, pour que la nuit suive.
def ar(x, y, w, h, c): return p(f'M{x} {y+h}V{y+w/2}A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}V{y+h}Z', c)
def fen(x, y, w=22, h=40, arc=False, volets=True, appui=True):
    """Une fenêtre : encadrement clair, vitre, volets ouverts, appui et son ombre."""
    s = (ar if arc else carre)(x-4, y-4, w+8, h+6, CR)+(ar if arc else carre)(x, y, w, h, BF)
    if volets: s += ''.join(carre(a, y, 11, h, BL)+''.join(tr(f'M{a+2} {y+d}h7', BF, 2) for d in range(7, h-3, 7)) for a in (x-16, x+w+5))
    return s+(carre(x-8, y+h, w+16, 5, CR)+carre(x-6, y+h+5, w+12, 3, OMB_) if appui else '')
def balcon(x, y, w): return carre(x-6, y+26, w+12, 6, CR)+carre(x-4, y+32, w+8, 4, OMB_)+tr(f'M{x-4} {y}H{x+w+4}'+''.join(f'M{a:.0f} {y}V{y+26}' for a in np.linspace(x-3, x+w+3, 8)), BF, 2.5)
def store(x, y, w, n=6):
    d = w/n; return ''.join(p(f'M{x+i*d:.1f} {y}h{d:.1f}l-5 20q{-d/2:.1f} 8 {-d:.1f} 0Z', BL if i % 2 else CR) for i in range(n))
def linge(x, y, w, t, D):
    """Deux perches, une corde, le linge qui bouge un peu."""
    s = tr(f'M{x} {y-8}V{y+46}M{x+w} {y-8}V{y+46}', OMB_, 4)+tr(f'M{x} {y}Q{x+w/2} {y+12} {x+w} {y}', BF, 2)
    for u, l, h, c in D:
        a, b = x+w*u, x+w*u+l; f = lambda v: y+24*((v-x)/w)*(1-(v-x)/w); m = 3.5*S(2.3*t+7*u); s += p(f'M{a:.1f} {f(a):.1f}L{b:.1f} {f(b):.1f}Q{b+m*.3:.1f} {f(b)+h*.5:.1f} {b+m:.1f} {f(b)+h:.1f}Q{(a+b)/2+m:.1f} {f(b)+h+4:.1f} {a+m:.1f} {f(a)+h:.1f}Q{a+m*.3:.1f} {f(a)+h*.5:.1f} {a:.1f} {f(a):.1f}Z', c)
    return s
def palmier(x, y, h, t, k=1.):
    a = 5*S(1.1*t+x); X, Y = x+16*k, y-h; s = p(f'M{x-7*k} {y}Q{x+2*k} {y-h*.5} {X-5*k} {Y}H{X+5*k}Q{x+13*k} {y-h*.5} {x+8*k} {y}Z', OMB_)+''.join(tr(f'M{x-3*k+14*k*u:.1f} {y-h*u:.1f}h{10*k:.1f}', BF, 2) for u in np.linspace(.12, .9, 8))
    for i, d in enumerate((-172, -146, -118, -88, -60, -34, -8, 14, 166)):
        r = math.radians(d+a*(1 if i % 2 else .6)); L = 78*k; ex, ey = X+L*C(r), Y+L*S(r)*.8+26*k; mx, my = X+L*.55*C(r), Y+L*.62*S(r)-10*k; nx, ny = 9*k*S(r), -9*k*C(r); s += p(f'M{X:.1f} {Y:.1f}Q{mx+nx:.1f} {my+ny:.1f} {ex:.1f} {ey:.1f}Q{mx-nx:.1f} {my-ny:.1f} {X:.1f} {Y:.1f}Z', BF if i % 2 else BL)
    return s
def pot(x, y, k=1, h=1.): return g(f'translate({x} {y}) scale({k})', ''.join(p(f'M-3 -26Q{a*.4:.0f} {-60*h:.0f} {a} {-b*h:.0f}Q{a*.4+8:.0f} {-46*h:.0f} 4 -26Z', c) for a, b, c in ((-30, 62, BF), (28, 66, BF), (-14, 84, BL), (14, 88, BF), (0, 94, BL)))+p('M-20 -30H20L14 0H-14Z', CR)+p('M6 -30H20L14 0H4Z', OMB_)+carre(-23, -34, 46, 7, CR))
def pigeon(x, y, s_=1, k=1.): return g(f'translate({x} {y}) scale({s_*k} {k})', p(poly(lissage([(-26, -7, 1), (-8, -17), (8, -20), (12, -29), (19, -31), (24, -26, 1), (19, -23), (17, -11), (6, -4), (-8, -5)], 6)), BF)+tr('M2 -5V0M7 -5V0', BF, 2))
def chat(x, y, t): q = 7*S(1.6*t); return g(f'translate({x} {y})', p(poly(lissage([(-24, 0, 1), (-26, -20), (-14, -36), (-4, -42), (-8, -58), (-7, -70, 1), (0, -63), (8, -63), (14, -70, 1), (15, -56), (10, -44), (12, -20), (14, 0, 1)], 6)), BF)+f'<path d="M-20 -4Q-44 {2+q*.3:.1f} {-46+q:.1f} 26" fill="none" stroke="{BF}" stroke-width="6" stroke-linecap="round"/>')
@lru_cache(None)
def lierre(x, y, w, seed):
    """Une plante qui déborde du mur."""
    r = random.Random(seed); s = ''; n = int(w/9)
    for i in range(n):
        u = (i+.5)/n; l = (20+66*math.sin(math.pi*u)**1.3)*r.uniform(.55, 1.1); a = x+w*u
        for j in range(int(l/9)+2): s += el(a+r.uniform(-7, 7), y-10+9*j, 8.5-.05*j, 7, BF if (i+j) % 3 else BL)
    return s+''.join(el(x+w*r.uniform(.1, .9), y-6+r.uniform(0, 34), 4.2, 4.2, CR) for _ in range(int(w/13)))
@lru_cache(None)
def derriere():
    """Un deuxième rang de maisons, plus haut dans la ville."""
    s = ''
    for x, y, w in ((-60, 318, 120), (44, 262, 118), (150, 300, 110), (302, 226, 110), (504, 236, 120), (606, 206, 96), (690, 254, 120), (912, 236, 116), (1010, 196, 120)):
        s += carre(x, y, w, 260, SAB)+carre(x+w-20, y, 20, 260, OMB_)+carre(x-4, y-7, w+8, 10, PAP)
        for i, a in enumerate(range(int(x+16), int(x+w-34), 30)): s += (ar if (x+i) % 4 else carre)(a, y+24, 13, 24, BF)
    s += p('M318 219A40 40 0 0 1 398 219Z', CR)+p('M366 181A40 40 0 0 1 398 219H378Q382 196 366 181Z', OMB_)+tr('M358 180V160', CR, 4)+el(358, 158, 4.5, 4.5, CR)      # la coupole
    s += carre(548, 118, 38, 120, PAP)+carre(576, 118, 10, 120, OMB_)+carre(541, 112, 52, 9, CR)+carre(556, 78, 22, 36, CR)+carre(572, 78, 6, 36, OMB_)+p('M553 80Q556 60 567 54Q578 60 581 80Z', BL)+tr('M567 55V42', CR, 3)+ar(560, 138, 12, 26, BF)+''.join(p(f'M548 {y}l9.3 -8l9.3 8l9.4 -8V{y+5}l-9.4 -8l-9.3 8l-9.3 -8Z', BL) for y in (188, 204))
    return s
@lru_cache(None)
def facades():
    s = fen(252, 348, 18, 34, True, False)+fen(348, 344, 20, 36)+carre(230, 326, 142, 4, SAB)
    s += fen(452, 296, 26, 56, True, False)+balcon(446, 330, 38)+''.join(p(f'M{x} 276l7 7l-7 7l-7 -7Z', BL) for x in range(398, 490, 17))
    s += store(598, 372, 78)+carre(604, 392, 62, 30, BF)+fen(712, 330, 20, 42, True)+fen(768, 330, 20, 42, True, False)+carre(620, 306, 174, 4, SAB)
    s += fen(866, 282, 20, 40, True, False)+''.join(p(f'M{x} 256l6 6l-6 6l-6 -6Z', BL) for x in range(808, 896, 15))+tr('M812 342H892', SAB, 4)
    s += fen(1010, 372, 20, 36)+fen(1082, 300, 22, 42, True)
    for x, y, n in ((492, 346, 9), (902, 328, 6)): s += ''.join(carre(x+i*15, y-12, 8, 14, CR) for i in range(n))           # créneaux des terrasses
    return s
@lru_cache(None)
def mur():
    r = random.Random(4); s = ''
    for i in range(15):                                         # l'enduit parti par endroits : des pierres dessous
        x, y = r.uniform(-60, 1120), r.uniform(468, 578)
        if not (120 < x < 244 or 875 < x < 1000 or 480 < x < 640): s += ''.join(carre(x+a, y+b, w, 9, SAB) for a, b, w in ((0, 0, 24), (28, 0, 16), (9, 13, 22), (35, 13, 13))[:r.choice((2, 3, 4))])
    s += carre(-200, 588, 1500, 3, SAB)+''.join(p(f'M{x} 594l8 8l-8 8l-8 -8Z', BL) for x in range(-196, 1300, 21) if not 465 < x < 655)
    for x in (150, 905):                                        # les portes
        s += carre(x-14, 484, 92, 12, CR)+carre(x-12, 496, 88, 4, OMB_)+''.join(carre(x+a, y, 20, h, BF)+carre(x+a+3, y+3, 14, h-6, BL) for a in (7, 37) for y, h in ((514, 50), (574, 56)))+el(x+27, 580, 3, 3, CR)+el(x+37, 580, 3, 3, CR)+carre(x-16, 632, 96, 9, CR)+carre(x-16, 641, 96, 4, JF)
        a = x+92 if x < 560 else x-50; s += tr(f'M{a} 520h14v8' if x < 560 else f'M{a+22} 520h-14v8', BF, 3)+p(f'M{a+7-(0 if x < 560 else 6)} 528h14l4 22h-22Z', CR)+carre(a+5-(0 if x < 560 else 6), 526, 18, 4, BF)+carre(a+4-(0 if x < 560 else 6), 550, 20, 4, BF)
    # la fontaine dans son arc
    s += g('translate(186 0)', ar(322, 484, 104, 156, CR)+ar(331, 493, 86, 147, SAB)+''.join(p(f'M{x} {y}l8 8l-8 8l-8 -8Z', BL) for y in (548, 566) for x in range(342, 412, 16))+tr('M374 584v9', BF, 7)+tr('M374 596V612', CR, 3)+carre(300, 588, 148, 24, PAP)+p('M318 610H430L420 640H328Z', SAB)+p('M392 610H430L420 640H398Z', OMB_)+carre(312, 603, 124, 9, CR)+carre(312, 612, 124, 4, OMB_))
    return s+''.join(pot(x, 643, k, h) for x, k, h in ((122, .62, 1.), (246, .52, .8), (874, .52, .8), (998, .62, 1.), (454, .5, 1.), (666, .5, 1.)))
RX, RY = 440, 226                                             # le cercle tient dans l'image, avec de la marge des deux côtés
def dalles():
    """Autour du cercle, de grandes dalles droites, symétriques."""
    s = ''.join(tr(f'M{540+x*.36:.1f} 647L{540+x*1.6:.1f} 1500', JO, 2.5) for i in range(12) for x in (-(70+140*i), 70+140*i)); y = 672; d = 34
    while y < 1500: s += tr(f'M-200 {y:.0f}H1300', JO, 2.5); y += d; d *= 1.24
    return s+el(PX, PY, RX, RY, JA)
@lru_cache(None)
def pave():
    """Les pavés du cadran, en rond, à peine plus foncés que le sol."""
    s = dalles(); r = random.Random(2)
    for j, (a, b, n) in enumerate(((.20, .33, 14), (.33, .46, 20), (.46, .59, 26), (.59, .72, 32))):
        s += el(PX, PY, RX*a, RY*a, 'none', JO, 2.5)
        for i in range(n):
            if r.random() < .30: continue
            w = 2*math.pi*(i+.5*(j % 2))/n; s += tr(f'M{PX+RX*a*S(w):.1f} {PY-RY*a*C(w):.1f}L{PX+RX*b*S(w):.1f} {PY-RY*b*C(w):.1f}', JO, 2.5)
    st = lambda R, q, d: poly([(PX+RX*(R if i % 2 == 0 else R*q)*S(math.pi*i/8+d), PY-RY*(R if i % 2 == 0 else R*q)*C(math.pi*i/8+d)) for i in range(16)])
    s += p(st(.195, .60, 0), JO)+p(st(.120, .60, 0), JA)
    for i in range(0, 360, 5):                                  # les minutes, entre les heures
        if i % 15: w = math.radians(i); s += el(PX+RX*.90*S(w), PY-RY*.90*C(w), 4, 2.6, JF)
    return s
PX, PY, PK = L3.PX, L3.PY, L3.PK
def ville(k):
    t = _TT[0]; s = derriere()+palmier(986, 440, 214, t, 1.)+palmier(112, 440, 150, t, .8)+palmier(66, 440, 196, t, .9)
    s += g('translate(-60 -58)', alger())+g('translate(-470 -40)', alger())+facades()
    s += linge(242, 262, 126, t, ((.07, 24, 34, CR), (.32, 30, 26, BL), (.62, 18, 38, PAP), (.80, 17, 24, BL)))+linge(934, 288, 88, t+1, ((.10, 22, 28, BL), (.42, 28, 34, CR)))
    s += pot(400, 254, .40)+pot(500, 254, .34, .8)+pot(640, 284, .42)+pot(664, 284, .32, .8)+pot(910, 236, .36)+pigeon(742, 281, 1, .62)+pigeon(772, 281, -1, .58)
    s += carre(-200, 430, 1500, 210, PAP)+carre(-200, 420, 1500, 24, CR)+carre(-200, 444, 1500, 10, SAB)+carre(-200, 612, 1500, 28, SAB)
    for x in (150, 905): s += carre(x-8, 496, 80, 144, CR)+carre(x, 504, 64, 136, BL)+tr(f'M{x+32} 504V640', BF, 4)
    s += mur()+lierre(296, 424, 132, 5)+lierre(692, 424, 132, 7)+lierre(-30, 424, 110, 8)+lierre(1010, 424, 120, 9)+g('translate(474 421) scale(.58)', chat(0, 0, t))+pigeon(222, 420, 1, .8)+pigeon(256, 420, -1, .74)
    s = g('translate(-20 0)', s)+carre(-200, 638, 1500, 1100, JA)+carre(-200, 638, 1500, 8, JO)+clip('M-200 647H1300V1740H-200Z', pave())+''.join(pot(x-20, 646, k_, h) for x, k_, h in ((122, .62, 1.), (246, .52, .8), (874, .52, .8), (998, .62, 1.), (454, .5, 1.), (666, .5, 1.)))+el(PX, PY, RX, RY, 'none', JF, 9)+el(PX, PY, RX*.8, RY*.8, 'none', JF, 5)
    for i, b in enumerate(range(0, 360, 15)):
        u, v = S(math.radians(b)), -C(math.radians(b)); q0 = .83 if i % 3 else .74; s += tr(f'M{PX+RX*q0*u:.0f} {PY+RY*q0*v:.0f}L{PX+RX*.965*u:.0f} {PY+RY*.965*v:.0f}', JF, 7 if i % 3 else 14)
    if k >= 1: return s
    for i, (a, b) in enumerate(L3.NUI): s = s.replace(f'"{a}"', f'"@{i}"')
    for i, (a, b) in enumerate(L3.NUI): s = s.replace(f'"@{i}"', f'"{teinte(b, a, k)}"')
    return s
L3.ville = ville
_p12 = L3.plan12
def plan12(t, lui=True): _TT[0] = t; return _p12(t, lui)
L3.plan12 = plan12


# ------------------------------------------------------------ 4 et 5 : la campagne et la tombe
BLE = '#ffc94f'
def loin_route(x, y): return float(np.min(np.hypot(L3._C[:, 0]-x, L3._C[:, 1]-y)))
def pierre(x, y, k): return p(f'M{x} {y}l{-26*k:.1f} {12*k:.1f}l{8*k:.1f} {5*k:.1f}l{26*k:.1f} {-9*k:.1f}Z', JF)+p(poly(lissage([(x-10*k, y+3*k), (x-9*k, y-7*k), (x+1*k, y-12*k), (x+11*k, y-6*k), (x+11*k, y+3*k), (x, y+6*k)], 5)), CR)+p(poly(lissage([(x-10*k, y+3*k), (x-6*k, y-1*k), (x+4*k, y+1*k), (x+11*k, y+3*k), (x, y+6*k)], 5)), SAB)
def touffe(x, y, k, c=JF): return p(f'M{x-8*k:.1f} {y-9*k:.1f}L{x-2*k:.1f} {y}L{x-1*k:.1f} {y-15*k:.1f}L{x+2.5*k:.1f} {y}L{x+9*k:.1f} {y-11*k:.1f}L{x+5*k:.1f} {y+2*k:.1f}H{x-4*k:.1f}Z', c)
def agave(x, y, k): return g(f'translate({x} {y}) scale({k})', p('M0 0L-58 27L-34 32L8 8Z', JF)+''.join(p(f'M-5 0Q{a*.5-4:.0f} {b*.6:.0f} {a} {b}Q{a*.5+7:.0f} {b*.4:.0f} 6 2Z', c) for a, b, c in ((-34, -14, BF), (34, -16, BF), (-24, -34, BL), (25, -36, BF), (-9, -46, BF), (9, -48, BL))))
def muret(P, k=1., seed=1):
    """Pierres sèches posées l'une contre l'autre."""
    r = random.Random(seed); L = np.array(P, float)
    for _ in range(4): L = np.vstack([L[:1], np.column_stack([L[:-1]*.75+L[1:]*.25, L[:-1]*.25+L[1:]*.75]).reshape(-1, 2), L[-1:]])
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]; o = s = ''; a = 0; pts = []
    while a < d[-1]: w = r.uniform(11, 17)*k; pts.append((np.interp(a+w/2, d, L[:, 0]), np.interp(a+w/2, d, L[:, 1]), w)); a += w*.88
    for x, y, w in pts: o += p(f'M{x-w/2:.1f} {y}l{-22*k:.1f} {11*k:.1f}h{w:.1f}l{22*k:.1f} {-11*k:.1f}Z', JF)
    for x, y, w in sorted(pts, key=lambda q: q[1]): h = r.uniform(11, 15)*k; s += p(f'M{x-w/2:.1f} {y+2*k:.1f}V{y-h*.7:.1f}Q{x-w/2:.1f} {y-h:.1f} {x-w*.2:.1f} {y-h:.1f}H{x+w*.25:.1f}Q{x+w/2:.1f} {y-h:.1f} {x+w/2:.1f} {y-h*.6:.1f}V{y+2*k:.1f}Z', CR if r.random() < .68 else PAP)+p(f'M{x-w/2:.1f} {y+2*k:.1f}V{y-h*.35:.1f}H{x+w/2:.1f}V{y+2*k:.1f}Z', SAB)
    return o+s
def ferme(x, y, k):
    """Une petite ferme blanche, son puits."""
    q = p('M-46 0L-128 46L-60 54L74 8Z', JF)+carre(-50, -54, 78, 56, CR)+carre(28, -40, 46, 42, PAP)+carre(12, -54, 16, 56, SAB)+carre(-54, -60, 86, 8, CR)+carre(28, -45, 50, 7, CR)+carre(62, -38, 12, 40, SAB)
    q += ar(-26, -34, 18, 36, BL)+carre(-43, -36, 10, 13, BF)+carre(42, -28, 10, 13, BF)
    return g(f'translate({x} {y}) scale({k})', q+p('M112 6L70 28L82 32L122 14Z', JF)+carre(98, -12, 26, 20, CR)+carre(114, -12, 10, 20, SAB)+el(111, -12, 13, 5, INK)+tr('M99 -12V-34H123V-12', BF, 3))
BLOCS = [[(-60, 700), (120, 640), (200, 760), (150, 940), (-60, 1000)], [(1140, 960), (960, 1010), (880, 1160), (980, 1300), (1140, 1330)]]
CHAMP = [(470, 408), (600, 372), (770, 392), (830, 470), (800, 560), (660, 566), (520, 520)]
MUR = (790, 1050, 913, 14)                                    # le mur où il s'assoit au 6, hors de vue aux plans 4 et 5 : début, fin, pied, hauteur d'un rang
@lru_cache(None)
def rang(j, x0, x1, large=False):
    """Un rang de pierres, en repère du pays ; y = 0 en haut du rang. """
    r = random.Random(70+j); s = ''; a = MUR[0]-(6 if j % 2 else 0); h = MUR[3]; Q = []
    while a < x1: w = r.uniform(12, 20); Q.append((a, w, r.random())); a += w
    a = Q[0][0]
    while a > x0: w = r.uniform(12, 20); a -= w; Q.append((a, w, r.random()))
    s = carre(min(q[0] for q in Q), 0, max(q[0]+q[1] for q in Q)-min(q[0] for q in Q), h, SAB)
    for a, w, u in Q: P = lambda y0, y1: p(poly(lissage([(a+.7, y0+1.4, 1), (a+w*.25, y0+.2), (a+w*.75, y0+.2), (a+w-.7, y0+1.4, 1), (a+w-.6, y1-1.6, 1), (a+w*.7, y1-.4), (a+w*.3, y1-.4), (a+.6, y1-1.6, 1)], 5)), CR if u < .66 else PAP); s += P(0, h)+p(f'M{a+.8:.1f} {h-3.4}Q{a+w/2:.1f} {h-2.2} {a+w-.8:.1f} {h-3.6}V{h-1.5}Q{a+w/2:.1f} {h-.1} {a+.8:.1f} {h-1.5}Z', OMB_, op=.7)
    return s
BOL6 = (164, 14, .165)                                       # le bol, posé derrière lui, en unités du corps
AX6 = 880
BRANCHE = [(672, 946), (728, 922), (784, 906), (840, 904), (896, 918), (956, 958), (1030, 1002), (1120, 1026), (1260, 1030)]      # le deuxième chemin : au lieu de suivre le cortège, il continue vers la droite
def ouverte(P, n=12):
    """Une courbe douce qui passe par tous les points, sans se refermer."""
    P = np.array([2*np.array(P[0])-P[1], *P, 2*np.array(P[-1])-P[-2]], float); o = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]): o += [tuple(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)) for u in np.arange(n)/n]
    return o+[tuple(P[-2])]
def ligne(P, e=1.5): return __import__('shapely.geometry', fromlist=['LineString']).LineString(P).buffer(e)
def bez(a, b, c, d): return [tuple((1-u)**3*np.array(a)+3*u*(1-u)**2*np.array(b)+3*u*u*(1-u)*np.array(c)+u**3*np.array(d)) for u in np.linspace(0, 1, 24)]
@lru_cache(None)
def terrain():
    """Le sol (formes à plat) et ce qui est posé dessus (x, y, dessin) : les plans 4 et 5 les montrent d'en haut, le 6 à hauteur d'homme."""
    r = random.Random(21); F = []; I = []; BR_ = ligne(ouverte(BRANCHE), 27)
    for P in BLOCS:
        G = Poly_(lissage(P, 8)).buffer(0); F += [(ligne(bez((-80, y), (200, y-46), (500, y+40), (1200, y-30))).intersection(G), JF) for y in range(620, 1400, 21)]
    Q_ = Poly_(lissage(CHAMP, 8)).buffer(0); F.append((Q_, BLE)); F += [(ligne(bez((430, y), (560, y-34), (700, y-26), (860, y+22))).intersection(Q_), JO) for y in range(380, 640, 17)]
    for x, y in ((566, 446), (646, 424), (728, 446), (612, 502), (700, 512), (772, 508)): I.append((x, y, p(f'M{x} {y}l-34 17l22 6l22 -14Z', JF)+p(f'M{x-13} {y+4}Q{x-15} {y-13} {x} {y-22}Q{x+15} {y-13} {x+13} {y+4}Q{x} {y+9} {x-13} {y+4}Z', JO)+tr(f'M{x-13} {y-6}Q{x} {y-1} {x+13} {y-6}', JF, 3)))
    route = L15.pays_formes()[0][-1][0]; angle = unary_union([route, BR_]).buffer(46).buffer(-46).intersection(box(700, 780, 1010, 1040)).buffer(.5)      # l'angle entre les deux chemins, arrondi
    F += [(BR_, CR), (angle, CR)]
    A_ = [(x, y, k) for _, x, y, k in L15.pays_formes()[1]]; Pt = __import__('shapely.geometry', fromlist=['Point']).Point; Q8 = Q_.buffer(8)
    libre = lambda x, y: BR_.distance(Pt(x, y)) > 14 and not Q8.contains(Pt(x, y)) and all(math.hypot(x-a, y-12*k-b+22*k) > 46*k for a, b, k in A_) and not (225 < x < 400 and 600 < y < 730) and not (MUR[0]-34 < x < MUR[1]+20 and MUR[2]-26 < y < MUR[2]+30)
    for i in range(290):
        x, y = r.uniform(-20, 1100), r.uniform(330, 1400); k = .55+y/1900; d = loin_route(x, y)
        if d < 50+34*y/1360 or (30 < x < 250 and 430 < y < 540) or not libre(x, y): continue
        I.append((x, y, touffe(x, y, k*r.uniform(.6, 1.05), JF if r.random() < .6 else JO) if r.random() < .8 else pierre(x, y, k*r.uniform(.35, .8))))
    for u in range(20, int(L3._LG)-120, 23):                      # des cailloux au bord de la route
        (x, y), (a, b) = L3.sur(u), L3.sur(u+4); n = math.hypot(a-x, b-y) or 1; w = np.interp(u, [0, L3._LG], [26, 92])/2+7; sg = r.choice((-1, 1)); X, Y = x-(b-y)/n*w*sg, y+(a-x)/n*w*sg
        if r.random() < .55 and libre(X, Y): I.append((X, Y, pierre(X, Y, .20+.22*Y/1360*r.uniform(.8, 1.5))))
    I.append((560, 246, ferme(560, 246, .82)))
    I += [(a[0], a[1], agave(*a)) for a in ((452, 1100, 1.), (40, 590, .8), (930, 640, .75), (520, 738, .7), (806, 1010, .9), (420, 400, .6))]
    return F, sorted(I, key=lambda q: q[1])
def plat(G):
    d = ''
    for H in getattr(G, 'geoms', [G]):
        if not H.is_empty and H.geom_type == 'Polygon': d += ''.join(poly(list(a.coords)) for a in (H.exterior, *H.interiors))
    return d
def bol6(): return g(f'translate({BOL6[0]} {BOL6[1]}) scale({-BOL6[2]} {BOL6[2]})', L1.bol(0))
@lru_cache(None)
def sols():
    F, I = terrain(); return ''.join(p(plat(G), c) for G, c in F if not G.is_empty)+''.join(q for _, _, q in I)
def arbre1(i, x, y, k, t):
    a = 1.5*S(2*t+i); return p(poly([(x, y), (x-70*k, y+34*k), (x-52*k, y+44*k), (x+10*k, y+9*k)]), JF)+el(x+a, y-16*k, 21*k, 25*k, BF)+tr(f'M{x} {y+16*k:.1f}V{y-2*k:.1f}', INK, 5*k)+(el(x+a-15*k, y-6*k, 13*k, 13*k, BF)+el(x+a+15*k, y-3*k, 12*k, 11*k, BF) if i % 2 else '')+p(poly(lissage([(x+a+2*k, y-35*k), (x+a+14*k, y-28*k), (x+a+17*k, y-14*k), (x+a+8*k, y-20*k)], 6)), BL)+''.join(el(x+a+u*k, y+v*k, 2.6*k, 2.6*k, BL) for u, v in ((-9, -24), (-5, -8), (5, -4)))
def arbre2(t):
    """Les mêmes arbres, avec leur tronc et leur lumière."""
    return ''.join(arbre1(i, x, y, k, t) for i, x, y, k in L15.pays_formes()[1])
_pays = L3.pays
def pays(t, large): return _pays(t, large)+(sols()+arbre2(t) if large < 1.05 else '')
L3.pays = pays
@lru_cache(None)
def clos():
    s = muret([(6, 432), (60, 424), (140, 422), (226, 430)], .72, 11)+''.join(el(x-9*k, y+1, 4*k, 3*k, BF)+el(x-3*k, y+3, 4*k, 3.4*k, BL)+el(x-7*k, y-3, 2.4*k, 2.4*k, CR)+el(x+1*k, y-1, 2.4*k, 2.4*k, CR) for x, y, k in ((60, 472, 1), (152, 474, 1), (86, 510, 1.1), (184, 514, 1.1)))
    return s
def abord():
    """Autour de la fosse : planches, corde, gerbe, mottes."""
    r = random.Random(6); s = p('M250 706L372 706L366 713L245 713Z', SAB)+p('M245 713H366V716H245Z', JF)
    s += ''.join(el(r.uniform(FX-24, FX+122), FY-16+r.uniform(-4, 6), r.uniform(1.6, 3.6), r.uniform(1.4, 2.6), c) for c in (JO, JF)*9)
    x, y = 392, 700; s += ''.join(el(x, y, a, a*.5, 'none', PAP, 2.6)+el(x, y+1.4, a, a*.5, 'none', JF, .8) for a in (12, 8, 4.4))      # la corde lovée
    return s
def gerbe(x, y, k):
    s = p(f'M{x} {y}l{-34*k} {15*k}l{12*k} {7*k}l{32*k} {-12*k}Z', JF); r = random.Random(3)
    for i in range(14): a = 2*math.pi*i/14; s += el(x+13*k*C(a), y-14*k+13*k*S(a), 5*k, 4.4*k, BF if i % 2 else BL)
    return s+''.join(el(x+13*k*C(a), y-14*k+13*k*S(a), 2.6*k, 2.6*k, CR) for a in (.3, 1.5, 2.4, 3.6, 4.6, 5.5))
_cim = L19.cimetiere
def cimetiere(): return clos()+_cim()+abord()+gerbe(FX-34, FY-2, .9)
L19.cimetiere = cimetiere


# ------------------------------------------------------------ 18 → 19 : un seul zoom, vers le rocher. Même cadre d'arrivée, donc 20 et 21 ne bougent pas.
_v19 = L11.vue19; ZT = (41.20, 44.06)
def _aff(V): (a, b), (c, _) = V(0, 0), V(1000, 0); return (c-a)/1000, a, b
_S1, _X1, _Y1 = _aff(_v19(43.2)[2]); _Y1 += L16.BAS; L16.BAS = 0
def vue19(t):
    """Entre deux cadres de même orientation il y a toujours un point fixe : on zoome vers lui, sans glisser."""
    z = G_.z17(t); a, x, y = z, 540*(1-z), 760*(1-z); f = rampe(*ZT, t); r1 = _S1/a; px, py = (_X1-r1*x)/(1-r1), (_Y1-r1*y)/(1-r1); r = r1**f
    A, X, Y = a*r, px+r*(x-px), py+r*(y-py); return 0, A/z, lambda u, v: (X+A*u, Y+A*v)
_id = lambda t: (0, 1, lambda x, y: (x, y))
def plan1819(t):
    L11.vue19 = _id
    try: s = L11.plan1819(t)                                      # il applique z17 lui-même ; on ajoute le reste
    finally: L11.vue19 = vue19
    A, X, Y = _aff(vue19(t)[2]); z = G_.z17(t); r = A/z; return g(f'translate({X-r*540*(1-z):.3f} {Y-r*760*(1-z):.3f}) scale({r:.5f})', s.replace('translate(540.0 760.0) scale(1.0000) translate(-540.0 -760.0)', ''))
L11.vue19 = vue19


def episode(t):
    if 41.20 <= t < L16.A20: return (fond(JA) if t >= 42.05 else '')+plan1819(t)
    return L19.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
