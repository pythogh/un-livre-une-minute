"""Livre 06, plans 14 à 31. Chaque plan est dessiné en temps local u (0 = début du plan) pour sa durée de script ; seul PLANS porte le calage.
PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/lot2.py [instants…]"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lot1 import *
from lot1 import _f
from scene import chute
GS = '#6d6670'


def tout(s, c): return re.sub(r'#[0-9a-f]{6}', c, s)                                            # une seule couleur : l'ombre de la figure
def vers(s, c, k): return re.sub(r'#[0-9a-f]{6}', lambda m: teinte(m[0], c, k), s)
def homme(a, arme=None, **k): return soldat(a, bardamu=True, arme=None, **k)


def lola(t, marche=0, geste=0.):
    """Infirmière, de profil vers la droite, 100 de haut."""
    b = .8*abs(S(marche)); q = 2*S(marche)
    s = p(f'M{-7+q:.1f} -12L{-8+q:.1f} -1H{5+q:.1f}L{0+q:.1f} -5V-12ZM{3-q:.1f} -12L{2-q:.1f} -1H{15-q:.1f}L{9-q:.1f} -5V-12Z', NO)
    s += g(f'translate(0 {-b:.1f})', p(f'M-9 -78Q0 -84 9 -77L10 -54L{17+q:.1f} -10H{-15+q*.5:.1f}L-9 -54Z', CR)+p(f'M-9 -78Q-4 -82 0 -80L-1 -54L{-2+q*.5:.1f} -10H{-15+q*.5:.1f}L-9 -54Z', OM)+p('M-10 -56H11V-51H-10Z', RO)
         + p(f'M-11 -79Q0 -86 10 -78L7 -62Q-4 -56 -17 -58Z', BF)+tr(f'M2 -73L{mix(10, 15, geste):.1f} {mix(-60, -69, geste):.1f}L{mix(17, 29, geste):.1f} {mix(-66, -64, geste):.1f}', BF, 6)+el(mix(18, 31, geste), mix(-67, -63.5, geste), 3, 3, PEAU)+(tr(f'M31 -63.5L{31+6*geste:.1f} {-63.5+1.4*geste:.1f}', PEAU, 2.4) if geste > .3 else '')
         + el(1, -90, 7.5, 8.5, PEAU)+p('M7 -90L11 -87L7 -85Z', PEAU)+p('M-4 -84Q-8 -92 -3 -98L4 -99L2 -92Z', '#5a3a2c')+p('M6 -100Q-6 -106 -10 -94Q-12 -82 -19 -70L-7 -72Q-4 -84 -3 -95L7 -96Z', CR))
    return s


def salle(j=1.):
    """La grande salle de l'hôpital, la même fenêtre qu'au plan 15."""
    s = fond(BM)+p('M-10 -10H760L250 1000H-10Z', BL)
    for X in (-110, 330, 770):
        Y, L, HH = 60, 420, 640; L = 340 if X != 330 else 420
        s += p(f'M{X-18} {Y+HH}V{Y+190}C{X-18} {Y-70} {X+L+18} {Y-70} {X+L+18} {Y+190}V{Y+HH}Z', CR)
        v = f'M{X} {Y+HH}V{Y+190}C{X} {Y-46} {X+L} {Y-46} {X+L} {Y+190}V{Y+HH}Z'; s += p(v, BN)
        if X == 330: s += clip(v, el(622, 235, 82, 82, CR))
        s += tr(f'M{X+L/2} {Y+4}V{Y+HH}M{X} {Y+190}H{X+L}M{X} {Y+400}H{X+L}', CR, 13)+p(f'M{X-46} {Y+HH}H{X+L+46}V{Y+HH+26}H{X-46}Z', CR)
    s += p('M-10 1010H1100V1400H-10Z', BF)+p('M-10 1010H1100V1026H-10Z', BN)
    for i in range(-7, 8): s += tr(f'M{540+i*110} 1026L{540+i*250} 1400', BN, 5)
    return s


# ------------------------------------------------------------ 14 : l'aveu, en ombres sur le paravent
def alite(t):
    """Lui dans son lit, de profil, 560 de large ; origine au sol, au milieu du lit."""
    q = 5*S(1.5*t)
    s = tr('M-270 0V-300M-270 -290Q-270 -310 -250 -310M260 0V-220M-270 -100H260M-270 -230H-262', NO, 14)
    s += p('M-262 -110V-160Q0 -176 252 -150V-110Z', NO)+p('M-258 -160Q-262 -236 -214 -250Q-180 -230 -166 -166Z', NO)      # matelas, oreiller
    s += p(f'M-200 -160Q-214 -262 -164 -286Q-112 -282 -96 -160Z', NO)
    s += g(f'rotate({3+3*S(1.3*t):.1f} -160 -286)', p('M-190 -284H-146V-262H-190Z', NO)+p('M-206 -330Q-206 -372 -166 -374Q-130 -372 -130 -334L-120 -316L-130 -312V-296Q-136 -282 -168 -282Q-206 -290 -206 -330Z', NO)+p('M-196 -362Q-196 -392 -166 -392Q-150 -402 -138 -390Q-128 -376 -132 -350Z', NO))
    s += tr(f'M-152 -262L-104 -206L{-52+q:.0f} {-236-q:.0f}', NO, 30)+el(-46+q, -242-q, 17, 17, NO)
    s += p(f'M-110 -150C-60 -170 -20 -240 30 -300Q56 -322 82 -296C110 -250 120 -190 150 -170L240 -150V-120H-110Z', NO)
    return s


def tour_eiffel(u, tours, z=1.):
    """Pied à y = 0, pointe à -1000. tours : nombre de tours de bandage posés."""
    w = lambda f: 6+262*(1-f)**2.55; N = 40; H = 1000; dr = [(w(i/N), -H*i/N) for i in range(N+1)]
    s = p(poly([(-x, y) for x, y in dr]+dr[::-1])+'M-120 6C-116 -150 116 -150 120 6Z', '#0c1a2b')
    d = poly([(-x, y) for x, y in dr]+dr[::-1]); c = ''
    for i in range(1, 23):                                                                      # treillis
        a, b = i/24, (i+1)/24; c += tr(f'M{-w(a):.0f} {-H*a:.0f}L{w(b):.0f} {-H*b:.0f}M{w(a):.0f} {-H*a:.0f}L{-w(b):.0f} {-H*b:.0f}M{-w(a):.0f} {-H*a:.0f}H{w(a):.0f}', BL, 5)
    s += clip(d, c)+tr('M-122 0C-118 -156 118 -156 122 0', BL, 11)+tr('M'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in dr)+'M'+'L'.join(f'{-x:.0f} {y:.0f}' for x, y in dr), BL, 5)+p('M-176 -196H176V-172H-176ZM-92 -452H92V-430H-92ZM-20 -930H20V-914H-20Z', '#0c1a2b')+tr('M0 -990V-1070', '#0c1a2b', 7)
    f0, pas = .235, .062
    for k in range(int(tours)+1):                                                               # le bandage s'enroule en montant
        a = f0+k*pas; q = min(1, tours-k)
        if q <= 0 or a > .84: continue
        x = w(a+.03)+9; y = -H*a; h = pas*H*1.16; inc = 26+x*.10; X = -x+2*x*q
        y1, y2 = y+inc*.5, y+inc*.5-inc*q
        s += p(f'M{-x:.0f} {y1:.0f}Q{(-x+X)/2:.0f} {(y1+y2)/2+9:.0f} {X:.0f} {y2:.0f}V{y2-h:.0f}Q{(-x+X)/2:.0f} {(y1+y2)/2-h+9:.0f} {-x:.0f} {y1-h:.0f}Z', CR)
        x3 = x*.38
        if X > x3: s += p(f'M{x3:.0f} {y1-inc*.69+4:.0f}L{X:.0f} {y2:.0f}V{y2-h:.0f}L{x3:.0f} {y1-inc*.69+4-h:.0f}Z', OM)
        s += tr(f'M{-x:.0f} {y1-6:.0f}Q{(-x+X)/2:.0f} {(y1+y2)/2+3:.0f} {X:.0f} {y2-6:.0f}', '#b7a680', 5)
    k = int(tours); a = min(.84, f0+k*pas); x = w(a+.03)+9; q = min(1, tours-k); return s, (-x+2*x*q, -H*a-20)


def plan14(u):
    n = 9.6*_f(.05, 2.15, u); k = douce(2.0, 2.6, u); s = fond(BM)+el(800, 270, 118, 118, CR)
    for x, y, w in ((200, 330, 230), (930, 420, 260)): X = x+18*u; s += p(f'M{X-w:.0f} {y}Q{X-w*.5:.0f} {y-34} {X:.0f} {y-18}Q{X+w*.6:.0f} {y-38} {X+w:.0f} {y}Q{X:.0f} {y+16} {X-w:.0f} {y}Z', BF)
    s += g('translate(0 330)', immeubles())+p('M-10 1130Q540 1090 1100 1130V1400H-10Z', '#0c1a2b')+p('M-10 1160Q540 1118 1100 1160V1174Q540 1132 -10 1174Z', BF)
    to, (bx, by) = tour_eiffel(u, n); s += g('translate(500 1150)', to)
    lx, ly = 880, 1268; hx, hy = lx-29*3.5, ly-66*3.5; bx, by = 500+bx, 1150+by; r = 40-2.2*n; ba = 10*S(5*u)
    s += tr(f'M{bx:.0f} {by:.0f}Q{(bx+hx)/2+60:.0f} {(by+hy)/2+90+ba:.0f} {hx:.0f} {hy-r*.4:.0f}', '#b7a680', 22)+tr(f'M{bx:.0f} {by:.0f}Q{(bx+hx)/2+60:.0f} {(by+hy)/2+90+ba:.0f} {hx:.0f} {hy-r*.4:.0f}', CR, 15)
    s += el(lx, ly+2, 86, 11, '#071220')+g(f'translate({lx} {ly}) scale(-3.5 3.5) rotate({-2*S(5*u):.1f})', lola(u, 0, .85+.15*S(5*u)))+el(hx, hy, r, r, CR)+el(hx, hy, r*.62, r*.62, 'none', OM, 5)+el(hx, hy, r*.25, r*.25, OM)
    # lui, sur un banc, la tête bandée comme la tour
    s += el(205, ly+2, 130, 12, '#071220')+tr(f'M110 {ly}V{ly-92}M300 {ly}V{ly-92}M96 {ly-94}H314M110 {ly-94}L96 {ly-190}M96 {ly-150}V{ly-196}', '#5a4a48', 13)
    ge = .5+.5*S(4*u); lui = assis(BL, BM, u, ge).replace(BF, RF); lui = lui[lui.index('<path', 5):]
    s += g(f'translate(196 {ly}) scale(1.62)', lui+g(f'rotate({3*ge:.1f} 0 -62)', p('M-12 -164L16 -161V-152L-13 -154Z', CR)))
    zz = 1+.02*u; cx, cy = 500, 700; Z = zoom(zz, 13, k); X, Y = mix(540, 500, k), mix(680, 770, k)
    s = g(f'translate(540 680) scale({Z:.3f}) translate({-X:.1f} {-Y:.1f})', s)
    return s


def plan15(u):
    k = 1-sort(0, .42, u); s = dessin_drap(u*1.03); return g(f'translate(540 {mix(680, 760, k):.0f}) scale({mix(1, 2.7, k):.3f}) translate(-540 {-mix(680, 1090, k):.0f})', s) if k > 0 else s




# ------------------------------------------------------------ 16 : le même lit ; elle accuse, la petite armée aussi, ses pieds rentrent sous le drap
def plan16(u):
    T = 1.957+u; pd = (1-rampe(.80, 1.02, u))*(1+.10*S(46*u)*rampe(.42, .6, u)); e = sort(0, .34, u); v = rampe(1.12, 1.4, u); x = mix(1220, 842, e)+70*v
    lo = g(f'translate({x:.0f} 1010) scale(-7.4 7.4) rotate({mix(5, -2, e)+1.5*S(3*u):.1f})', lola(u, 0, sort(.26, .5, u)))
    ar = ''
    for i, (X, sg) in enumerate(((70, 1), (172, 1), (274, 1), (1010, -1), (908, -1), (806, -1))):          # ils ressortent de derrière le drap et visent les pieds
        m = sort(.16+.05*(i % 3), .42+.05*(i % 3), u); vi = sort(.42+.04*(i % 3), .60+.04*(i % 3), u); av = 46*rampe(.8, 1.3, u)
        ar += g(f'translate({X+sg*av:.1f} {drap(X, T, 0)+8+170*(1-m):.1f}) scale({1.62*sg} 1.62)', soldat(av/1.62+8, fige=None if .8 < u < 1.3 else .9, arme=vi, lame='#dfe3e2'))
    return dessin_drap(T, pd, lo, ar)


# ------------------------------------------------------------ 17 à 19 : le stand de tir
RAILS = [(560, 1.35, 150, 62), (792, 1.8, 196, -74), (1040, 2.35, 262, 70)]                                 # y, échelle, écart, vitesse
def xr(r, i, T): y, k, sp, v = RAILS[r]; n = 12; return (i*sp+v*(T-3.65)+540+sp*n/2) % (sp*n)-sp*n/2+0
TIRS2 = []
def _tirs():
    q = random.Random(4); pris = set(); T = .45
    while T < 7.6:
        r = q.choice((0, 1, 2, 1, 2)); c = q.uniform(230, 850); L = [(abs(xr(r, i, T)-c), i) for i in range(12) if (r, i) not in pris and not (r == 2 and i in (0, 1, 11)) and 150 < xr(r, i, T) < 930]
        if L and not (3.2 < T < 4.3): i = min(L)[1]; pris.add((r, i)); TIRS2.append((T, r, i))
        T += q.choice((.2, .26, .32)) if T > .9 else .4
_tirs()


def cible(r, i, T):
    y, k, sp, v = RAILS[r]; x = xr(r, i, T)
    if not -60 < x < 1140: return ''
    h = next((a for a, b, c in TIRS2 if (b, c) == (r, i)), None); f = 1
    if h is not None and T > h: w = T-h; f = max(.07, 1-(w/.13)**2) if w < .13 else .07+.10*abs(S(18*w))*math.exp(-7*w)
    s = tr(f'M0 0V-14', GC, 5)+g('translate(0 -10)', soldat(0, fige=.3, drapeau=False)+el(1, -58, 10, 10, CR)+el(1, -58, 6.5, 6.5, RO)+el(1, -58, 2.6, 2.6, CR))
    return g(f'translate({x:.1f} {y}) scale({k*(1 if v > 0 else -1):.2f} {k*f:.3f})', s)+p(f'M{x-22*k:.0f} {y-5}h{44*k:.0f}v12h{-44*k:.0f}Z', GC)


def stand(T, bleu='', volet=0.):
    s = fond(BN)
    s += ''.join(el(x, y, 3.5, 3.5, CR) for x, y in ((40, 60), (160, 30), (420, 50), (640, 22), (900, 58), (1040, 26)))
    d = p('M100 240H980V1090H100Z', BL)+el(790, 420, 108, 108, CR)+p('M60 640Q250 480 470 590T1020 520V1100H60Z', BM)+p('M60 800Q360 690 620 800T1020 740V1100H60Z', BF)
    for x, y, w in ((260, 360, 120), (560, 330, 90)): X = x+14*S(.8*T+x); d += p(f'M{X-w:.0f} {y}q20 -50 {w*.6:.0f} -40q40 -50 {w*.8:.0f} 0q60 -10 {w*.5:.0f} 40Z', '#dfe6ea')
    for r, (y, k, sp, v) in enumerate(RAILS):
        d += p(f'M100 {y+4}H980V{y+34}H100Z', NO); o = (v*T) % 40; d += p('M60 '+f'{y+34}'+''.join(f'L{80+j*40+o-60:.0f} {y+34}l20 18' for j in range(26))+f'V{y+34}Z', NO)
        d += ''.join(cible(r, i, T) for i in range(12) if not (r == 2 and i == 0))
        if r == 2: d += bleu
    for a, r, i in TIRS2:
        w = (T-a)/.16
        if 0 <= w < 1:
            y, k, *_ = RAILS[r]; d += g(f'translate({xr(r, i, a):.0f} {y-60*k:.0f}) rotate({a*90:.0f})', p(eclat(0, 0, 74*(.5+w*.7), 30*(.5+w*.7), 9, 3), CR)+p(eclat(0, 0, 40*(.5+w*.5), 18, 8, 5), RO))
    s += clip('M100 240H980V1090H100Z', d)
    if volet > 0:
        yv = mix(240, 1076, volet); s += clip('M100 240H980V1090H100Z', p(f'M100 100H980V{yv:.0f}H100Z', '#4a6a86')+''.join(tr(f'M100 {yv-18-j*48:.0f}H980', BF, 8)+tr(f'M100 {yv-28-j*48:.0f}H980', '#6f8fab', 4) for j in range(18))+p(f'M100 {yv-20:.0f}H980V{yv:.0f}H100Z', BN))
    for x in (30, 980):                                                                         # montants torsadés
        s += clip(f'M{x} 200H{x+70}V1100H{x}Z', p(f'M{x} 200H{x+70}V1100H{x}Z', CR)+''.join(p(f'M{x} {180+j*110+0}l70 -50v55l-70 50Z', RO) for j in range(10)))
    s += p('M-10 120H1090V250H-10Z', RO)+p('M-10 238H1090V252H-10Z', RF)
    s += ''.join(p(f'M{-10+i*100} 250h100l-50 54Z', CR if i % 2 else RF) for i in range(11))+p('M-10 128L540 34L1090 128Z', RF)+p('M60 126L540 46L1020 126Z', RO)
    s += ''.join(el(40+i*100, 184, 17, 17, CR if (int(T*6)+i) % 3 else OM) for i in range(11))
    s += p('M-10 1088H1090V1140H-10Z', OM)+p('M-10 1130H1090V1146H-10Z', '#a08f6e')+p('M-10 1146H1090V1400H-10Z', RF)+''.join(p(f'M{i*180+10} 1172h150v230h-150Z', RO) for i in range(6))
    return s


def plan17(u): z = 1+.012*u; return g(f'translate(540 640) scale({z:.3f}) translate(-540 -640)', stand(u, cible(2, 0, u).replace(RO, BL) if False else bleu_(u)))


def bleu_(T):
    """La cible bleue. À T = 3,1 + 0,42 elle se baisse derrière le rail, puis s'en va."""
    y, k, *_ = RAILS[2]; x = xr(2, 0, T); v = T-3.1; b = p(f'M{x-22*k:.0f} {y-5}h{44*k:.0f}v12h{-44*k:.0f}Z', GC)
    if v > 1.12: return b
    bas = 250*rampe(.40, .54, v)*(1-.24*rampe(.86, 1.0, v)); mi = el(1, -58, 10, 10, CR)+el(1, -58, 6.5, 6.5, RO)+el(1, -58, 2.6, 2.6, CR)
    return clip(f'M100 240H980V{y+2}H100Z', g(f'translate({x:.1f} {y-8+bas:.1f}) scale({k})', soldat(0, bardamu='uni', arme=None, fige=.9)+mi))+b

def plan18(u):
    T = 3.1+u; y, k, *_ = RAILS[2]; b = bleu_(T); dev = ''; q = (u-.56)/.24
    if 0 < q < 1.4: X = -200+1500*q; b += p(f'M{X:.0f} {y-58*k:.0f}l-300 -7v14Z', CR)+(p(eclat(xr(2, 0, T), y-58*k, 60, 24, 9, 3), CR) if False else '')
    if u > 1.12:                                                                                # il enjambe le rail et file
        x0 = xr(2, 0, 4.22); w = rampe(1.12, 1.42, u); m = max(0, u-1.42)*270; X = x0+70*w+m; Y = mix(y+110, 1118, w)-150*S(PI*w)
        dev = (el(X, 1120, 40, 7, '#a08f6e') if w > .8 else '')+(g(f'translate({X:.1f} {Y:.1f}) scale({k}) rotate({10*S(PI*w):.1f})', soldat(m/k+30, bardamu='uni', arme=None, fige=.55 if w < 1 else None)) if w > .35 else clip(f'M0 0H1080V{y+2}H0Z', g(f'translate({X:.1f} {Y:.1f}) scale({k})', soldat(0, bardamu='uni', arme=None, fige=.55))))
    s = stand(T, b)+dev; kz = douce(0, .5, u)*(1-douce(1.35, 2.25, u)); z = mix(1.037, 1.38, kz) if u < 1 else mix(1, 1.38, kz)
    return g(f'translate(540 {mix(640, 735, kz):.0f}) scale({z:.3f}) translate(-540 {-mix(640, 930, kz):.0f})', s)

def plan19(u):
    T = 5.4+u; k = RAILS[2][1]; tir = [(.75, 1.25), (1.45, 1.95), (2.15, 2.65), (2.8, 3.3)]; v = 0; b = 0
    for i, (a, c) in enumerate(tir): v += .25*sort(a, c, u); b += S(PI*_f(a-.16, c-.1, u))
    x1 = xr(2, 0, 4.22)+70+270*.88; X = min(888, x1+270*u); mar = X < 887
    noir = rampe(3.35, 4.1, u); s = stand(T, p('M0 0Z', GC), v*.985)
    hy = 1118-105*k*(1-.0)+34*k*min(1, b)*.9; cor = tr(f'M930 250V{hy:.0f}M930 {hy:.0f}q8 40 -6 90', OM, 9)
    s += cor+el(X, 1120, 46, 7, '#a08f6e')
    corps = soldat(X/k, bardamu='uni', arme=None, fige=None if mar else .9)
    s += g(f'translate({X:.1f} 1118) scale({k} {k*(1-.10*min(1, b)):.3f}) rotate({5*min(1, b):.1f})', corps)
    if not mar: s += tr(f'M{X+6:.0f} {1118-70*k*(1-.1*min(1, b)):.0f}L930 {hy+10:.0f}', BF, 15)+el(930, f'{hy+8:.0f}', 10, 10, PEAU)
    e = sort(0, .9, u); r = rampe(2.7, 3.5, u); xl = mix(-60, 210, e)-150*r; s += el(xl, 1120, 46, 7, '#a08f6e')+g(f'translate({xl:.0f} 1118) scale({-2.45 if u > 2.7 else 2.45} 2.45) rotate({-3*S(1.4*u):.1f})', lola(u, 12*e+10*r))
    if noir > 0:                                                                                 # il ne reste que la ligne de lumière
        s += p('M-10 -10H1100V1400H-10Z', '#0b1626', op=noir)+p(f'M{mix(100, -10, rampe(3.6, 4.2, u)):.0f} 1074H{mix(980, 1100, rampe(3.6, 4.2, u)):.0f}V1088H{mix(100, -10, rampe(3.6, 4.2, u)):.0f}Z', CR, op=min(1, 2*noir))
    return s


# ------------------------------------------------------------ 20 : le paquebot
def plan20(u):
    a = rampe(0, .3, u); d = 330*u+90*u*u; ci = '#0b1626'; s = fond(teinte(ci, BM, a))+el(200, 210, 90, 90, teinte(ci, CR, a))
    c = p('M-900 1090V420H760L880 330H960L830 1090Z', NO)+p('M-900 1040H838L830 1092H-900Z', RO)+p('M-900 420H760L772 410V396H-900Z', CR)
    for r, y in enumerate((520, 620, 720)): c += ''.join(el(690-j*88-r*8, y, 17, 17, CR if (j*3+r) % 5 else BF) for j in range(17))
    c += p('M-900 396V300H380V396Z', CR)+p('M-900 300V230H240V300Z', '#dfe3e2')+''.join(p(f'M{330-j*70} 322h40v42h-40Z', BN) for j in range(16))
    for x in (60, -230): c += p(f'M{x} 232L{x+34} -40H{x+154}L{x+120} 232Z', RO)+p(f'M{x+26} 24L{x+34} -40H{x+154}L{x+146} 24Z', NO)
    for i in range(10): f = (u*.9+i/10) % 1; c += el(f'{120-420*f:.0f}', f'{-60-120*f:.0f}', f'{40+70*f:.0f}', f'{30+50*f:.0f}', '#5a6b7c')
    c += tr('M400 396V350H900M'+'M'.join(f'{x} 396V350' for x in range(440, 780, 40)), CR, 5)+g('translate(640 398) scale(1.25)', homme(0, fige=.3))
    s += g(f'translate({-60+d:.0f} {4*S(3*u):.1f})', vers(c, ci, 1-a) if a < 1 else c)
    s += p('M-10 1080H1100V1400H-10Z', teinte(ci, BF, a))+p('M-10 1074'+''.join(f'Q{i*60+20} {1066+8*S(i+7*u):.0f} {i*60+50} 1076' for i in range(19))+'V1090H-10Z', CR)
    r = random.Random(3); s += ''.join(tr(f'M{(r.uniform(-100, 1100)-120*u):.0f} {1110+i*13}h{r.uniform(60, 200):.0f}', teinte(ci, BL if i % 3 else CR, a), 6) for i in range(20))
    return s


# ------------------------------------------------------------ 21 à 24 : troncs, gratte-ciel, pistons
TOURS = [(-40, 200, 150, 0), (178, 150, 330, 1), (752, 160, 260, 1), (930, 210, 90, 0)]                          # x, largeur, sommet, plan
def fenetres(x, w, y0, y1, g_, lum, base):
    r = random.Random(g_); s = ''; n = max(2, int(w//46)); pas = (w-20)/n
    for j in range(int((y1-y0)//58)):
        for i in range(n):
            c = r.random(); s += p(f'M{x+14+i*pas:.0f} {y0+26+j*58}h{pas-14:.0f}v34h{-(pas-14):.0f}Z', teinte(base, CR if c < .34 else (RO if c < .42 else BM), lum))
    return s


def tour(x, w, y, col, g_, lum, fl=1, bas=1400):
    s = p(f'M{x} {bas}V{y:.0f}H{x+w}V{bas}Z', col)
    if fl: s += p(f'M{x+w*.2:.0f} {y+2:.0f}V{y-46:.0f}H{x+w*.8:.0f}V{y+2:.0f}ZM{x+w*.38:.0f} {y-44:.0f}V{y-92:.0f}H{x+w*.62:.0f}V{y-44:.0f}Z', col)+tr(f'M{x+w/2:.0f} {y-90:.0f}V{y-160:.0f}', col, 7)
    return s+fenetres(x, w, y, min(bas, 1240), g_, lum, col)


def pile(x, w, y, bas, lum, base, g_, dy=0):
    """Une pile de pièces haute comme un gratte-ciel."""
    r = random.Random(g_); s = ''; h = 38; n = int((bas-y)//h)+1; mi = teinte
    for i in range(n):
        yy = bas-(i+1)*h+dy; j = r.uniform(-8, 8); a = mi(base, CR if i % 2 else '#eadcb9', lum); o = mi(base, OM if i % 2 else '#bfae8a', lum)
        s += p(f'M{x+j+9:.0f} {yy}H{x+w+j-9:.0f}q9 0 9 9v{h-18}q0 9 -9 9H{x+j+9:.0f}q-9 0 -9 -9v{-(h-18)}q0 -9 9 -9Z', a)+p(f'M{x+w*.66+j:.0f} {yy}H{x+w+j-9:.0f}q9 0 9 9v{h-18}q0 9 -9 9H{x+w*.66+j:.0f}Z', o)
        s += tr('M'+'M'.join(f'{x+j+16+q*13:.0f} {yy+10}v{h-20}' for q in range(int((w-30)//13)+1)), mi(base, '#b7a680', lum), 4)+tr(f'M{x+j+4:.0f} {yy+h}H{x+w+j-4:.0f}', mi(base, '#7d6f55', lum), 4)
    yy = bas-n*h+dy; s += el(x+w/2+j, yy+4, w/2, w*.115, mi(base, '#fff8e8', lum))+el(x+w/2+j, yy+4, w/2-16, w*.115-7, 'none', mi(base, OM, lum), 5); return s


def palme(x, y, a, l, c):
    P = []; Q = []
    for i in range(13): f = i/12; X, Y = l*f, 120*f*f*(l/400); P.append((X, Y-46*S(PI*f)**.8)); Q.append((X, Y+(26 if i % 2 else 60)*S(PI*f)**.8))
    return g(f'translate({x} {y}) rotate({a:.1f})', p(poly(P+Q[::-1]), c))


def plan21(u):
    m = rampe(.78, 1.2, u); fd = teinte(RF, BN, m); s = fond(fd); tb = 1+.018*S(21*u)
    s += el(540, mix(560, 1150, m), 395*tb, 395*tb, RO)+el(540, mix(560, 1150, m), 300*tb, 300*tb, '#d9574f', op=.8*(1-m))
    s += p('M-10 1090Q540 1040 1100 1090V1400H-10Z', NO)
    q = 1-sort(.75, 1.05, u)
    if q > .02:                                                                                 # le lit sous la moustiquaire
        w = 6*S(2.6*u); b = tr('M540 300V520', CR, 5)+el(540, 524, 46, 12, OM)+p('M400 1030H690V1060H400ZM404 1060h14v60h-14ZM672 1060h14v60h-14Z', '#0f0d10')+p('M410 1032Q412 996 446 990H660Q684 996 684 1032Z', CR)
        b += p(f'M470 994Q500 {942+4*S(17*u):.0f} 560 {950+4*S(19*u):.0f}Q640 958 672 994Z', BL)+el(448, 976, 23, 21, PEAU)+p('M426 978Q424 950 446 952L458 946L462 960Q452 966 446 980Z', NO)
        b += p(f'M496 524H584Q{620+w:.0f} 800 {716+w:.0f} 1112H{364+w:.0f}Q{460+w:.0f} 800 496 524Z', CR, op=.42)+tr(f'M518 526Q{500+w:.0f} 820 {440+w:.0f} 1110M540 526V1110M562 526Q{580+w:.0f} 820 {640+w:.0f} 1110', CR, 5, .7)
        s += g(f'translate(540 1110) scale({mix(.3, 1, q):.3f}) translate(-540 -1110)', b, op=1) if q > .98 else g(f'translate(0 {700*(1-q):.0f})', b)
    for i, (x, w, y, d) in enumerate(TOURS):
        cb = 26*(1-m); X = lambda f: x+cb*S(f*5+i*2); c = teinte(NO, BF if d else '#14304c', m); top = mix(-60, y, m)
        s += p(f'M{X(0)-20*(1-m):.0f} 1400C{X(.3):.0f} 1000 {X(.6):.0f} 500 {X(1):.0f} {top:.0f}H{X(1)+w:.0f}C{X(.6)+w+12*(1-m):.0f} 500 {X(.3)+w:.0f} 1000 {X(0)+w+24*(1-m):.0f} 1400Z', c)
        if m > .45: s += clip(f'M-10 {top-60:.0f}H1100V1400H-10Z', pile(x, w, y, 1290, rampe(.9, 1.2, u), c, i+3))
    o = 420*m; ba = 4*S(2.4*u)
    for x, y, a, l in ((-30, 120, 18, 520), (40, 20, 48, 470), (-20, 330, -8, 380), (1110, 100, 165, 540), (1050, 0, 130, 470), (1100, 330, 190, 380), (420, -60, 62, 330), (700, -60, 112, 340)): s += palme(x, y-o*1.5, a+ba, l, NO)
    if m < .3: s += ''.join(g(f'translate({540+(150+i*40)*S(2.1*u+i*1.7):.0f} {640+120*C(2.9*u+i*2):.0f})', el(0, 0, 9, 5, NO)+tr(f'M0 0l-12 {-14*S(60*u+i):.0f}M0 0l12 {-14*S(60*u+i):.0f}M6 2l10 9', NO, 3)) for i in range(4))
    return s


ARR = [(60, 170, 520), (250, 140, 640), (420, 120, 740), (560, 130, 690), (680, 130, 600), (860, 160, 540)]
def ville(u, dy=None, k=1., lum=1.):
    s = fond(BN)+el(540, 330, 120, 120, CR)
    for i, (x, w, y) in enumerate(ARR): s += tour(x, w, mix(1300, y, k)+(dy(i+4) if dy else 0), '#1a3f66' if False else BM, i+20, lum*.8, bas=1400)
    return s


def plan22(u):
    """New York : une ville en piles de pièces ; lui en bas, les poches retournées."""
    k = sort(0, .5, u); s = ville(u, None, k)
    for i, (x, w, y, d) in enumerate(TOURS):
        t0 = (.18, .5, .34, .7)[i]; n = 1 if u > t0+.22 else 0; s += pile(x, w, y-38*n, 1290, 1, BF, i+3)
        if t0 <= u < t0+.22: q = (u-t0)/.22; s += g(f'translate({x} {mix(-120, y-34, q*q):.0f})', p(f'M9 0H{w-9}q9 0 9 9v20q0 9 -9 9H9q-9 0 -9 -9v-20q0 -9 9 -9Z', CR))+el(x+w/2, mix(-120, y-34, q*q), w/2, w*.115, '#fff8e8')
    s += p('M-10 1286H1100V1400H-10Z', NO)+p('M-10 1286H1100V1298H-10Z', GC)
    f = 3*S(6*u); po = p(f'M-12 -46L-19 -44Q{-29+f:.0f} -34 {-25+f:.0f} -26Q-18 -22 -14 -36Z', '#fff8e8')+p(f'M13 -46L20 -44Q{30-f:.0f} -34 {26-f:.0f} -26Q19 -22 15 -36Z', '#fff8e8')
    s += el(540, 1346, 78, 11, '#0a090b')+g('translate(540 1346) scale(3.0)', homme(0, fige=1.15)+po)
    return g(f'translate(540 1360) scale({1.10-.07*u:.3f}) translate(-540 -1360)', s)

def bielle(u, am, w0=9.5): return lambda i: am*S(w0*u+i*2.1)


def usine(u, am, w0=9.5):
    dy = bielle(u, am, w0); s = ville(u, dy, 1, 1-.4*_f(0, .5, u))
    for i, (x, w, y, d) in enumerate(TOURS):
        c = BF if d else '#14304c'; D_ = dy(i); s += pile(x, w, y+150, 880, 1, c, i+3, D_)+p(f'M{x-8} {870+D_:.0f}h{w+16}v46h{-w-16}Z', GS)+p(f'M{x-8} {870+D_:.0f}h{w+16}v12h{-w-16}Z', '#a39ca6')
        cx, cy = x+w/2, 1110; a = w0*u+i*2.1; bx, by = cx+62*C(a), cy+62*S(a); s += el(cx, cy, 116, 116, NO)+''.join(g(f'translate({cx} {cy}) rotate({math.degrees(a)+k*30:.0f})', p('M-16 -132H16V-100H-16Z', NO)) for k in range(12))+el(cx, cy, 84, 84, RF)+tr(f'M{cx:.0f} {910+D_:.0f}L{bx:.0f} {by:.0f}', '#a39ca6', 30)+el(bx, by, 24, 24, NO)+el(bx, by, 10, 10, CR)+el(cx, cy, 20, 20, CR)
    s += p('M-10 1210H1100V1262H-10Z', NO)+''.join(p(f'M{(i*70-260*u) % 1190-60:.0f} 1216h34l-14 40h-34Z', GS) for i in range(17))+''.join(el(20+i*110, 1282, 26, 26, GS)+tr(f'M{20+i*110} 1282l{24*C(-9*u):.0f} {24*S(-9*u):.0f}', NO, 7) for i in range(11))+p('M-10 1312H1100V1400H-10Z', GR)
    return s


def plan23(u):
    am = 90*rampe(0, .3, u); s = usine(u, am); d = 260*u
    for i in range(6):                                                                         # des caisses filent, les ouvriers marchent sur place
        X = (i*230+60-260*u*0) ; b = i == 2; s += g(f'translate({X} 1214) scale(1.72)', soldat(d/1.72+i*14, bardamu=b, arme=None, coul='#4d4751'))
    return g(f'translate({5*S(38*u)*rampe(.2, 1.4, u):.1f} {7*S(31*u)*rampe(.2, 1.4, u):.1f})', s)


LET.update({'T': 'M0 0H98V27H64V126H34V27H0Z', 'G': 'M54 -2Q90 -2 99 34L70 42Q66 26 53 26Q30 26 30 62Q30 100 54 100Q70 100 71 84H52V60H100V80Q98 128 53 128Q0 128 0 62Q0 -2 54 -2Z', 'D': 'M0 0H46Q98 4 98 63Q98 122 46 126H0ZM29 26V100H44Q68 98 68 63Q68 28 44 26Z', 'C': 'M54 -2Q90 -2 99 38L70 45Q66 26 53 26Q30 26 30 62Q30 100 53 100Q67 100 70 80L99 87Q91 128 54 128Q0 128 0 62Q0 -2 54 -2Z',
            'P': 'M0 0H52Q92 2 92 42Q92 82 52 84H29V126H0ZM29 25V60H48Q63 58 63 42Q63 27 48 25Z', 'N': 'M0 126V0H28L70 70V0H98V126H70L28 56V126Z'})
def lettre(c, x, y, k, a, fd=CR): d = LET[c]; return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k:.3f}) translate(-50 -63)', f'<path d="{d}" fill="{NO}" stroke="{NO}" stroke-width="20" stroke-linejoin="round" fill-rule="evenodd" transform="translate(4 6)"/><path d="{d}" fill="{fd}" fill-rule="evenodd"/>')


def plan24(u):
    s = fond(BL); co = [0, .1, .2, .3, .42, .52, .62]; n = 5; sec = sum(amorti(u-c, 20, 12, 70) for c in co)
    for i in range(n):                                                                         # pistons géants, haut contre bas
        w = 216; x = i*w; f = abs(S(PI*(u/.2+i*.5))); h = mix(250, 40, f)
        s += p(f'M{x+46} -10h124v{620-h:.0f}h-124Z', GS)+p(f'M{x+46} -10h40v{620-h:.0f}h-40Z', '#a39ca6')+p(f'M{x+6} {520-h:.0f}h204v110h-204Z', BN)+p(f'M{x+6} {520-h:.0f}h204v22h-204Z', BM)
        s += p(f'M{x+46} 1400V{760+h:.0f}h124V1400Z', GS)+p(f'M{x+46} 1400V{760+h:.0f}h40V1400Z', '#a39ca6')+p(f'M{x+6} {740+h:.0f}h204v110h-204Z', RF)+p(f'M{x+6} {740+h:.0f}h204v22h-204Z', RO)
        if f > .9: s += p(eclat(x+108, 685, 100, 40, 9, i), CR)
    for (c, x, y, a), t0 in zip((('T', 190, 430, -9), ('A', 420, 500, 5), ('G', 660, 420, -4), ('A', 890, 500, 8), ('D', 300, 860, -6), ('A', 545, 930, 4), ('C', 790, 860, 9)), co):
        if u >= t0-1e-6: e = sort(t0-.05, t0+.09, u); s += lettre(c, x+sec*.4, y+sec*(1 if x % 20 else -1), 2.05*mix(1.7, 1, e), a+sec*.25)
    return g(f'translate(0 {sec*.5:.1f})', s)


# ------------------------------------------------------------ 25 : un pas devant
def casquette(c='#8a7a6a'): return p('M-9 -91Q-12 -101 -2 -102Q9 -102 10 -94L10 -91Z', c)+p('M7 -94L18 -91L17 -88L7 -90Z', c)
def _rob(d, fige=None):
    s = vers(soldat(d, bardamu=True, arme=None, fige=fige), NO, 0).replace(BL, GS).replace(BM, '#565059').replace(BF, '#3d3841').replace(BN, NO)
    s = s.replace('M-8 -86Q-11 -97 -6 -100L-3 -103L0 -101L4 -104L6 -101L10 -101Q11 -96 8 -94Q0 -96 -3 -87Z', 'M-8 -85Q-10 -94 -6 -95L3 -94L-3 -87Z')
    i = s.rindex('</g>'); return s[:i]+casquette()+s[i:]


ECART, V25 = 560, 270
def lampe_h(x, on, u, i):
    c = CR if on > .5 else GS; s = tr(f'M{x} 1130V430', NO, 17)+p(f'M{x-30} 1130h60v-26h-60Z', NO)+p(f'M{x-34} 430L{x-24} 366H{x+24}L{x+34} 430Z', c)+p(f'M{x-32} 366L{x} 336L{x+32} 366Z', NO)+p(f'M{x-30} 430h60v12h-60Z', NO)
    return s


def plan25(u):
    cam = V25*u; b = 270; fin = 0; s = fond('#0c1c2e')
    r = random.Random(17); x = -200
    while x < 2900:                                                                            # murs de banlieue, volets clos
        w = r.choice((210, 260, 310)); h = r.choice((640, 760, 860)); X = x-cam*.55; c = r.choice((BN, '#132c48'))
        if -350 < X < 1150: s += p(f'M{X:.0f} 1100V{1100-h}H{X+w:.0f}V1100Z', c)+''.join(p(f'M{X+30+a*(w-40)/2:.0f} {1100-h+50+j*190}h{w/2-50:.0f}v110h{-(w/2-50):.0f}Z', '#0c1c2e') for a in range(2) for j in range(int(h//210)))
        x += w+r.choice((0, 0, 60))
    s += p('M-10 1100H1100V1400H-10Z', '#16202c')+p('M-10 1100H1100V1116H-10Z', BF)
    L = []
    for i in range(-1, 6):                                                                     # la lampe s'éteint dès qu'il l'a passée
        X = 330+i*ECART-cam
        if not -500 < X < 1600: continue
        on = 1-_f(0, .12, (b+70-X)/V25) if X < b+70 else 1
        if i >= 0 and X > b+ECART+260: on = _f(0, .1, (b+ECART+330-X)/V25+.0) if X < b+ECART+330 else 0
        if on > .5: s += p(f'M{X-26:.0f} 432H{X+26:.0f}L{X+250:.0f} 1140H{X-250:.0f}Z', CR, op=.24)+el(X, 1142, 252, 42, CR, op=.55)
        L.append((X, on, i))
    for X, on, i in L: s += lampe_h(X, on, u, i)
    k = 3.3
    for q, f, xx in ((cam, homme, b), (cam, _rob, b+ECART+20)): s += el(xx, 1150, 88, 11, '#0a0f16')+g(f'translate({xx:.0f} 1148) scale({k})', f((q)/k))
    s += p('M-10 1240H1100V1400H-10Z', '#0a0f16')+''.join(p(f'M{(i*150-cam) % 1350-140:.0f} 1240h120v12h-120Z', BF) for i in range(9))
    return s


# ------------------------------------------------------------ 26 : le médecin des pauvres
def maison(x, y, k, c, lum, g_=0, toit=RF):
    """Pavillon vu de trois quarts : deux murs, un toit, une cheminée. (x, y) : l'angle avant au sol."""
    f, o, t1, t2 = c; r = random.Random(g_); fe = teinte('#0c1c2e', '#ffe9b0', lum)
    s = p('M0 0L-120 -34V-150L0 -128Z', f)+p('M0 0L74 -30V-150L0 -128Z', o)+p('M-134 -148L-52 -232L40 -228L0 -122Z', t1)+p('M0 -122L40 -228L88 -148Z', t2)+p('M-60 -214V-268H-34V-222Z', o)+p('M-34 -222V-268L-24 -264V-224Z', f)
    s += p('M-98 -58L-64 -49V-100L-98 -107Z', fe)+p('M-46 -44L-18 -36V-92L-46 -98Z', fe)+tr('M-81 -54V-104M-32 -40V-95', o, 4)+p('M22 -11L50 -22V-92L22 -82Z', teinte('#0c1c2e', CR, .25*lum))
    return g(f'translate({x:.0f} {y:.0f}) scale({k})', s)


def plan26(u):
    """La route est un stéthoscope posé sur la banlieue ; les fenêtres battent comme un coeur."""
    bat = max(math.exp(-5*((u-c) % 1.05)) for c in (0, .22)) ; par = lambda q: 26*(u-1.3)*q
    s = fond('#1b426b')+p('M-10 -10H1100V300Q540 420 -10 300Z', '#143457')+el(230, 210, 84, 84, CR)
    r = random.Random(21)
    for x, h, w in ((90, 330, 40), (330, 250, 32), (470, 380, 46), (930, 300, 38), (1030, 390, 44)):          # usines, au loin
        X = x+par(.3); s += p(f'M{X-w/2:.0f} 640L{X-w*.36:.0f} {640-h}H{X+w*.36:.0f}L{X+w/2:.0f} 640Z', '#24517c')+p(f'M{X-w*.36:.0f} {640-h}H{X+w*.36:.0f}v18H{X-w*.37:.0f}Z', RF)
        for i in range(8): f = (u*.32+i/8+x*.01) % 1; s += el(f'{X+30*f+190*f*f:.0f}', f'{640-h-12-120*f:.0f}', f'{(12+52*f)*(1-f**5):.0f}', f'{(10+34*f)*(1-f**5):.0f}', '#3b6a94')
    s += p('M-10 590H140V560H250V600H420V540L460 520L500 540V600H700V566H860V600H1100V760H-10Z', '#24517c')
    s += p('M-10 690Q300 600 620 668T1100 640V1400H-10Z', '#173a5e')
    c1 = ('#3f6f98', '#2a5680', '#5b2a3a', '#47212f'); c2 = ('#6f97b8', '#3a6a93', '#8a2230', '#651a26'); c3 = ('#a9c0d0', '#5f89ab', '#a82c35', '#7a1f2a')
    for i, (x, y, k) in enumerate(((60, 700, .5), (215, 676, .46), (380, 668, .44), (560, 690, .46), (900, 690, .48), (1040, 672, .46))): s += maison(x+par(.5), y, k, c1, .35+.5*bat, i)
    s += p('M-10 800Q260 690 560 770T1100 740V1400H-10Z', '#12304f')
    for i, (x, y, k) in enumerate(((40, 850, .82), (250, 800, .74), (1040, 830, .86))): s += maison(x+par(.8), y, k, c2, .4+.6*bat, i+9)
    hx, hy, hk = 770+par(.9), 850, 1.62; s += maison(hx, hy, hk, c3, .55+.45*bat, 30)
    s += p('M-10 1010Q340 880 640 960T1100 960V1400H-10Z', '#0d243d')
    # le stéthoscope : deux branches au premier plan, puis la route-tuyau, puis le pavillon contre le mur
    dx, dy = hx-96, hy-116; P = bez(f'M470 1236C430 1130 830 1120 800 1030C770 950 300 1010 330 900C350 830 520 860 {dx-10:.0f} {dy+6:.0f}', 90); la = [mix(66, 21, (i/89)**.75) for i in range(90)]
    def tube(P, la, c, o, cl):
        n = len(P); T = np.gradient(P, axis=0); T /= np.hypot(*T.T)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; L = np.array(la)[:, None]/2
        return p(poly(list(P+N*L)+list((P-N*L)[::-1])), c)+p(poly(list(P+N*L)+list((P+N*L*.25)[::-1])), o)+p(poly(list(P-N*L*.66)+list((P-N*L*.42)[::-1])), cl)
    omb = ''.join(el(f'{a[0]+8:.0f}', f'{a[1]+w*.42:.0f}', f'{w*.62:.0f}', f'{w*.3:.0f}', '#081726') for a, w in list(zip(P, la))[:78:2]); s += omb
    for sg in (-1, 1): Q = bez(f'M{470+sg*400} 1420C{470+sg*330} 1290 {470+sg*150} 1330 470 1232', 40); s += tube(Q if sg > 0 else Q, [mix(74, 62, i/39) for i in range(40)], BL, BM, '#8fb8de')
    s += tube(P, la, BL, BM, '#8fb8de')+el(470, 1238, 52, 46, '#cfd8dc')+el(462, 1230, 36, 30, '#f1f4f4')
    R = 62*(1+.05*bat); s += el(dx+8, dy+8, R, R*1.06, '#2a5680')+el(dx, dy, R, R*1.06, '#8fa3b0')+el(dx-3, dy-3, R*.84, R*.9, '#dfe6ea')+el(dx-3, dy-3, R*.5, R*.54, 'none', '#8fa3b0', 6)
    for c in (0, .22, 1.05, 1.27, 2.1):                                                           # le battement s'entend à travers le mur
        q = (u-c)/.6
        if 0 < q < 1: s += el(dx, dy, f'{R+120*q:.0f}', f'{(R+120*q)*1.05:.0f}', 'none', CR, 9*(1-q)+1)
    ps = mix(.10, .40, _f(0, 2.6, u)); i = ps*89; j = int(i); f = i-j; X, Y = P[j]*(1-f)+P[j+1]*f; w = np.interp(i, range(90), la); vx = P[j+1][0]-P[j][0]; sg = 1 if vx >= -.4 else -1
    lon = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; k = w/66*2.75; d = np.interp(i, range(90), lon)/2.3
    s += el(X+4, Y-w*.22, 30*k/2, 5, '#123a5e')+g(f'translate({X:.1f} {Y-w*.2:.1f}) scale({sg*k:.3f} {k:.3f})', homme(d)+p('M8 -50H34V-32H8Z', '#8a5a3a')+tr('M15 -50Q21 -58 27 -50', '#8a5a3a', 3.5))
    return g(f'translate(540 700) scale({1+.022*u:.3f}) translate(-540 -700)', s)

# ------------------------------------------------------------ 27 et 28 : le taxi, le coup
def plan27(u):
    s = fond('#0a121d'); r = random.Random(8)
    s += p('M540 560L-500 1400H1580Z', '#16202c')
    for i in range(7):                                                                         # lignes et lumières de la rue filent vers le lointain
        f = 1-((i/7+u*.42) % 1); q = f**2.6; y = 566+900*q; w = 9+42*q; s += p(f'M{540-w*.35:.0f} {y:.0f}h{w*.7:.0f}l{w*.3:.0f} {70*q+4:.0f}h{-w*1.3:.0f}Z', '#4a5b70')
        for sg in (-1, 1): X = 540+sg*(46+900*q); Y = 540-470*q; R = 4+30*q; s += tr(f'M{X:.0f} {Y:.0f}V{566+330*q:.0f}', '#1d2b3b', 3+9*q)+el(f'{X:.0f}', f'{Y:.0f}', f'{R:.0f}', f'{R:.0f}', CR)
    vx, vy = 2.5*S(23*u), 4*S(17*u)+3*S(29*u); t = ''
    t += el(540, 1212, 380, 30, '#05080d')+p('M262 1110h96v100h-96ZM722 1110h96v100h-96Z', '#05080d')
    t += p('M226 1150V960Q226 900 276 880L330 690Q346 640 400 634H680Q734 640 750 690L804 880Q854 900 854 960V1150Q854 1166 838 1166H242Q226 1166 226 1150Z', NO)+p('M640 634H680Q734 640 750 690L804 880Q854 900 854 960V1150Q854 1166 838 1166H760V900Z', '#0f0d10')
    t += tr('M226 900Q540 868 854 900', GC, 8)+tr('M400 634H680', GC, 8)
    v = 'M372 850L396 712Q400 690 424 690H656Q680 690 684 712L708 850Q540 836 372 850Z'
    m = rampe(.75, 1.75, u); hr = 1.5*S(1.4*u)
    int_ = p(v, '#f3e2b8')+p('M620 690H684L708 850H650Z', '#ddc795')
    rob = p('M556 860Q560 800 612 796Q664 800 668 860Z', '#3d3841')+p('M598 806H626V780H598Z', '#3d3841')+el(612, 768, 27, 30, '#3d3841')+p('M582 758Q580 730 612 728Q646 730 644 758Z', '#5d5148')+p('M578 756H648V766H578Z', '#5d5148')
    mad = p('M414 860Q418 806 466 802Q514 806 518 860Z', RF)+g(f'translate({40*m:.0f} {4*m:.0f}) rotate({24*m+hr:.1f} 466 806)', p('M452 812H480V788H452Z', '#5a2a30')+el(466, 772, 27, 30, '#5a2a30')+p('M434 782Q428 732 466 730Q504 732 498 782Q490 764 466 762Q442 764 434 782Z', RO)+p('M432 774Q466 758 500 774V784Q466 770 432 784Z', RF))
    t += clip(v, int_+rob+g(f'translate({28*m:.0f} 0)', mad))+tr(v, GC, 9)
    t += el(540, 1010, 92, 92, '#05080d')+el(540, 1010, 60, 60, GC)+el(540, 1010, 22, 22, NO)+p('M250 1096H830V1122H250Z', GS)
    for x in (290, 790): t += el(x, 1010, 25, 25, RF)+el(x, 1010, 17+1.5*S(20*u), 17+1.5*S(20*u), RO)
    t += p('M470 612H610V640H470Z', CR)
    t += p('M250 1230Q290 1290 300 1400H270Q250 1300 250 1230ZM790 1230Q800 1300 780 1400H810Q836 1300 830 1230Z', RF)
    kz = douce(.35, 1.9, u); z = mix(1, 1.62, kz); return g(f'translate(540 {mix(800, 690, kz):.0f}) scale({z:.3f}) translate(-540 {-mix(800, 790, kz):.0f})', s+g(f'translate({vx:.1f} {vy:.1f})', t))


def plan28(u):
    s = fond('#0a0a0d'); e = sort(0, .13, u); sec = amorti(u, 26, 7, 60); fa = 1-rampe(.5, .78, u)
    s += p('M-10 900H1100V1400H-10Z', '#15141a')
    for j in range(6):
        y = 905+j*j*13+j*24
        for i in range(-1, 14): w = 90+j*16; s += tr(f'M{540+(i-6.5)*w+(j % 2)*w/2:.0f} {y}q{w/2-6:.0f} -12 {w-14} 0', '#2a2730', 7)
    ec = p(eclat(540, 430, 560*e+60, 280*e+40, 13, 4, .1*u), RO)+p(eclat(540, 430, 380*e+40, 210*e+30, 11, 7, -.1*u), RF)
    for c, x, a in (('P', 270, -9), ('A', 540, 3), ('N', 815, 9)): ec += lettre(c, 540+(x-540)*mix(.4, 1, e)+sec*.5, 430+sec, 2.55*mix(.5, 1, e), a)
    s += vers(ec, '#0a0a0d', 1-fa) if fa < 1 else ec
    x = mix(420, 640, sort(.05, .72, u)); y = chute(u, 760, 1120, -300, 5200, .3); r = 520*sort(.05, .72, u)
    ca = g('scale(7.4) translate(0 92)', casquette('#a08a72')+p('M-9 -92H10V-90H-9Z', '#6b5a4a')); ca = g(f'translate({x:.0f} {y+34:.0f}) rotate({r-520:.0f} 0 -34)', ca)
    s += el(x+10, 1152, 96, 12, '#05080d')+(vers(ca, '#0a0a0d', 1-fa) if fa < 1 else ca)
    return s


# ------------------------------------------------------------ 29 : l'allumette
def fanal():                                                                                   # point exact où s'allume le bateau du plan 30
    a = douce(-1.1, 3.9, 0); y1 = mix(905, 1150, a); z = mix(.42, 1.12, a); return 540, y1-268*z, 15*z+3


def plan29(u):
    """Le stand après la bataille : tout le monde est couché, un seul tient debout. Sa cible devient le fanal du bateau."""
    fx, fy, fr = fanal(); k = douce(.72, 1.4, u); n = rampe(.82, 1.36, u); y, ec, *_ = RAILS[2]; s = fond(BN)
    d = p('M100 240H980V1090H100Z', BM)+el(790, 420, 108, 108, CR)+p('M60 640Q250 480 470 590T1020 520V1100H60Z', BF)+p('M60 800Q360 690 620 800T1020 740V1100H60Z', '#143457')
    for r, (yy, kk, sp, v) in enumerate(RAILS):
        d += p(f'M100 {yy+4}H980V{yy+34}H100Z', NO)+p(f'M60 {yy+34}'+''.join(f'L{40+j*40} {yy+34}l20 18' for j in range(26))+f'V{yy+34}Z', NO)
        for i in range(-4, 5):
            x = 540+i*sp+(30 if r == 1 else 0)
            if r == 2 and i == 0: continue
            d += p(f'M{x-22*kk:.0f} {yy-5}h{44*kk:.0f}v12h{-44*kk:.0f}Z', GC)+g(f'translate({x-46*kk:.0f} {yy-15*kk:.1f}) rotate({90+2*S(i*3)}) scale({kk} {kk})', soldat(0, fige=1.2+.3*S(i), arme=.05).replace(CR, OM))
            if r == 2 and i == 1: d += g(f'translate({x+34:.0f} {yy-4}) scale(2.9) translate(0 92)', casquette('#a08a72'))
    b = 2.2*S(3*u); d += p(f'M{540-22*ec:.0f} {y-5}h{44*ec:.0f}v12h{-44*ec:.0f}Z', GC)+g(f'translate(538 {y-8}) scale({ec} {ec*(1+.012*S(3*u)):.4f})', soldat(0, bardamu='nu', arme=None, fige=1.15)+el(1, -58, 10, 10, CR)+el(1, -58, 6.5, 6.5, RO)+el(1, -58, 2.8, 2.8, CR))
    for i in range(3): f = (u*.9+i/3) % 1; d += el(f'{566+80*f:.0f}', f'{y-8-88*ec-26*f:.0f}', f'{(7+16*f)*(1-f):.0f}', f'{(5+11*f)*(1-f):.0f}', '#cfe0ec', op=.8)
    s += clip('M100 240H980V1090H100Z', d)+p('M60 126L540 46L1020 126Z', RF)+p('M-10 120H1090V250H-10Z', RO)+p('M-10 238H1090V252H-10Z', RF)+''.join(p(f'M{-10+i*100} 250h100l-50 54Z', CR if i % 2 else RF) for i in range(11))
    for x in (30, 980): s += clip(f'M{x} 200H{x+70}V1100H{x}Z', p(f'M{x} 200H{x+70}V1100H{x}Z', CR)+''.join(p(f'M{x} {180+j*110}l70 -50v55l-70 50Z', RO) for j in range(10)))
    s += ''.join(el(40+i*100, 184, 17, 17, CR if u < .25+.05*((i*7) % 11) else RF) for i in range(11))                    # les ampoules s'éteignent une à une
    s += p('M-10 1088H1090V1140H-10Z', OM)+p('M-10 1146H1090V1400H-10Z', RF)+''.join(p(f'M{i*180+10} 1172h150v230h-150Z', RO) for i in range(6))
    px, py = 538+ec, y-8-58*ec; z = mix(1.06+.10*u, fr/(2.8*ec), k); X, Y = mix(540, fx, k), mix(800, fy, k); cx, cy = mix(540, px, k), mix(830, py, k)
    s = g(f'translate({X:.1f} {Y:.1f}) scale({z:.3f}) translate({-cx:.1f} {-cy:.1f})', s)
    if n > 0: s += p('M-10 -10H1100V1400H-10Z', NO, op=n)+el(fx, fy, fr, fr, CR, op=n)+el(fx, fy, 26, 26, CR, op=.28*n)
    return s

def plan30(u): return dessin_aube(u*3.4/3.1)


# ------------------------------------------------------------ 31 : la tasse vide, au matin
def assis_anse(t):
    """Assis de profil, tourné vers la droite, les jambes dans le vide ; origine sous l'assise. 95 au-dessus."""
    a = 12*S(2.2*t); b = -12*S(2.2*t+.5); s = ''
    for q, c, x in ((b, BN, 30), (a, BF, 36)): e = math.radians(8+q); mx, my = x+40*S(e), 40*C(e); s += tr(f'M-2 -8L{x} -8L{mx:.1f} {my:.1f}', c, 15)+g(f'translate({mx:.1f} {my:.1f}) rotate({-8-q:.1f})', p('M-7 -2H7L19 6V10H-7Z', NO))
    f = 1.5*S(1.3*t); m = (34+3*S(1.1*t), -58)
    s += g(f'rotate({f:.1f})', p('M-15 0C-20 -36 -16 -60 2 -64Q16 -62 17 -44L16 -2Z', BL)+p('M-15 0C-20 -36 -16 -60 -6 -63Q-9 -30 -4 0Z', BM)+p('M-4 -67H10V-58L3 -53Z', CR)
         + el(5, -80, 11, 12.5, PEAU)+p('M14 -82L20 -77L15 -75Z', PEAU)+p('M-8 -74Q-13 -92 -5 -96L-2 -100L3 -96L8 -101L10 -96L16 -96Q18 -89 13 -86Q4 -90 0 -76Z', NO)
         + tr(f'M2 -52L18 -34L{m[0]:.1f} {m[1]}', BM, 9.5)+el(m[0]+1, m[1]-1, 5, 5, PEAU)+tr(f'M{m[0]+3:.1f} {m[1]-3}l10 -4', '#8a7a6a', 3))
    return s

def plan31(u):
    z = 1+.012*u; Z, yr = 1.36, 560; niv = rampe(3.3, 4.0, u); ciel = CR
    s = fond(ciel)+el(300, mix(470, 380, _f(0, 4, u)), 130, 130, RO)
    r = random.Random(11); x = -60
    for w, h in ((190, 330), (170, 420), (150, 290), (210, 240), (160, 220), (190, 300), (170, 400), (200, 330)):
        y = 760-h; c = '#a9c5d8' if h % 4 else '#8fb2cd'; s += p(f'M{x} 950V{y}L{x+22} {y-50}H{x+w-22}L{x+w} {y}V950Z', c)+''.join(p(f'M{x+22+a*(w-44)/3:.0f} {y+30+b*80}h{(w-44)/3-16:.0f}v46h{-(w-44)/3+16:.0f}Z', '#7ba3c2') for a in range(3) for b in range(3)); x += w-4
    s += g('translate(0 -30)', store(u*.8))
    f = lambda q: g(f'translate(392 {yr+RY*Z:.1f}) scale({Z})', q)
    s += f(el(0, 372, 640, 236, NO)+el(0, 352, 640, 236, BL)+el(0, 352, 606, 216, 'none', BM, 5)+g('translate(-60 0)', el(0, 330, 372, 92, BM))+el(0, 312, 372, 92, OM)+el(0, 304, 372, 92, CR)+el(0, 304, 318, 74, 'none', BL, 7)+el(-30, 312, 176, 42, OM))
    corps = f'M{-RX} 0C{-RX+4} 150 -210 286 -140 300Q0 326 140 300C210 286 {RX-4} 150 {RX} 0Z'; bd = lambda c: p(f'M{-RX-10} 128Q0 300 {RX+10} 128V160Q0 334 {-RX-10} 160Z', c)+p(f'M{-RX-10} 172Q0 346 {RX+10} 172V180Q0 354 {-RX-10} 180Z', c)
    omb = 'M-90 -20C-150 120 -120 240 -40 320H-400V-20Z'
    c = tr('M296 72C420 34 452 120 392 182C352 222 290 226 254 208', OM, 40)+tr('M296 68C414 34 442 118 384 176C348 212 290 218 254 202', CR, 27)+p(corps, CR)+clip(corps, bd(BL)+p(omb, OM)+clip(omb, bd(BM)))+el(0, 0, RX, RY, CR)
    ix, iy = RX-20, RY-9; ded = f'M{-ix} 0a{ix} {iy} 0 1 0 {2*ix} 0a{ix} {iy} 0 1 0 {-2*ix} 0Z'
    d = el(0, 0, ix, iy, OM)+p(f'M{-ix} 0A{ix} {iy} 0 0 1 60 {-iy}L20 140H{-ix}Z', '#bfae8a')+el(0, 92, 214, 76, '#8a6a52')+el(0, 95, 200, 68, '#efe4cb')+el(20, 100, 90, 28, '#6b4a38')+el(26, 102, 66, 18, NO)
    if niv > 0: d += el(0, mix(100, 18, niv), mix(90, ix-5, niv**.6), mix(26, iy-3, niv**.6), NO)
    c += clip(ded, d)
    n = 17; av = 24*u+7; P = []                                                                  # la colonne tourne toujours
    pts = [(RX*.965*C(a), RY*.955*S(a)) for a in [2*PI*i/720 for i in range(721)]]; cu = [0]
    for a, b in zip(pts, pts[1:]): cu.append(cu[-1]+math.hypot(b[0]-a[0], (b[1]-a[1])*1.6))
    import bisect
    for i in range(n): q = (i*cu[-1]/n+av) % cu[-1]; j = min(719, bisect.bisect(cu, q)-1); P.append((pts[j], i))
    for (X, Y), i in sorted(P, key=lambda e: e[0][1]):
        e = .47*(1+.14*Y/RY); c += g(f'translate({X:.2f} {Y:.2f}) scale({e*(1 if Y < 0 else -1):.3f} {e:.3f})', soldat(av/e+i*17, drapeau=i == 12, lame='#7d8a97')+(g('translate(21 -166)', etoffe(u)) if i == 12 else ''))
    c += g('translate(376 38) scale(1.62)', assis_anse(u))
    for i in range(9): q = (u*.42+i/9) % 1; c += el(f'{376+80+34*q+9*S(7*q+i):.1f}', f'{-66-150*q:.1f}', f'{(3+13*q)*(1-q**3):.1f}', f'{(3+10*q)*(1-q**3):.1f}', '#dfe6e6')
    return g(f'translate(540 700) scale({z:.3f}) translate(-540 -700)', s+f(c))


DUREES = [(14, 2.6, plan14), (15, 1.9, plan15), (16, 1.4, plan16), (17, 3.1, plan17), (18, 2.3, plan18), (19, 4.2, plan19), (20, .9, plan20), (21, 1.2, plan21), (22, 1.4, plan22), (23, 1.6, plan23), (24, .8, plan24), (25, 3.5, plan25), (26, 2.6, plan26), (27, 2.6, plan27), (28, .8, plan28), (29, 1.4, plan29), (30, 3.1, plan30), (31, 4.0, plan31)]
PLANS2 = []; _t = 26.5
for _n2, _d, _f2 in DUREES: PLANS2.append((round(_t, 3), _d, _f2)); _t += _d
FIN2 = round(_t, 3)
def dessin2(t):
    a, d, f = [x for x in PLANS2 if t >= x[0]-1e-6][-1]; return f(max(0, t-a))


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin2, 'out/celine-lot2', 26.5, FIN2, instants=T or None)
