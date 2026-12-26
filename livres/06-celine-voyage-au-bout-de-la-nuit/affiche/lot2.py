"""Livre 06, plans 14 à 31. Chaque plan est dessiné en temps local u (0 = début du plan) pour sa durée de script ; seul PLANS porte le calage.
PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/lot2.py [instants…]"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import re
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


def tour_eiffel(u, tours):
    """Pied à y = 0, pointe à -1000. Le bandage ne couvre que le milieu, comme sur une jambe ; il épouse la tour. Renvoie aussi le point où il se déroule."""
    w = lambda f: 6+262*(1-f)**2.55; N = 40; H = 1000; dr = [(w(i/N), -H*i/N) for i in range(N+1)]
    d = poly([(-x, y) for x, y in dr]+dr[::-1]); s = p(d, '#0c1a2b'); c = ''
    for i in range(0, 23):
        a, b = i/24, (i+1)/24; c += tr(f'M{-w(a):.0f} {-H*a:.0f}L{w(b):.0f} {-H*b:.0f}M{w(a):.0f} {-H*a:.0f}L{-w(b):.0f} {-H*b:.0f}M{-w(a):.0f} {-H*a:.0f}H{w(a):.0f}', BL, 5)
    s += clip(d, c)+p('M-124 4C-118 -160 118 -160 124 4Z', BM)+tr('M-124 0C-118 -160 118 -160 124 0', BL, 13)+tr('M'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in dr)+'M'+'L'.join(f'{-x:.0f} {y:.0f}' for x, y in dr), BL, 6)
    s += p('M-182 -196H182V-170H-182ZM-92 -452H92V-428H-92ZM-22 -930H22V-912H-22Z', '#0c1a2b')+tr('M-182 -196H182M-92 -452H92', BL, 5)+tr('M0 -990V-1070', '#0c1a2b', 7)
    f0, pas = .245, .043; top = f0+pas*tours; q = tours % 1; e = lambda f: w(f)+9+4*abs(S(PI*(f-f0)/pas))
    fs = [f0-.012+(top+.03-f0)*i/60 for i in range(61)]; bd = poly([(-e(f), -H*f) for f in fs]+[(e(f), -H*f) for f in fs[::-1]]); x1 = w(top)+12
    li = f'M-260 40L-260 {-H*(top-pas*.5)+x1*.16:.0f}L{x1*1.3:.0f} {-H*(top+pas*.25)-x1*.16:.0f}L260 40Z'
    lg = ''.join(tr(f'M{-w(f0+k*pas)-20:.0f} {-H*(f0+k*pas)+w(f0+k*pas)*.17+8:.0f}Q0 {-H*(f0+k*pas)+16:.0f} {w(f0+k*pas)+20:.0f} {-H*(f0+k*pas)-w(f0+k*pas)*.17+8:.0f}', '#b7a680', 5) for k in range(0, int(tours)+2))
    om = poly([(e(f)*.36, -H*f) for f in fs]+[(e(f)+6, -H*f) for f in fs[::-1]])
    s += clip(bd, clip(li, p(bd, CR)+p(om, OM)+lg)); return s, (x1*.55, -H*(top+.004))

def lui_dos(t, c=1., m=0., vt=0.):
    """Assis de dos, 420 de haut, origine à l'assise. Le même homme au fond du trou (13) et sur le lit (14).
    c : 0 = capote de soldat, 1 = pyjama. m : 1 = les mains sur la tête, 0 = bras baissés ; en s'écartant, elles découvrent le bandage. vt : voûté, il tremble."""
    b = 4*S(1.8*t)*(1-vt)+vt*(2.2*S(31*t)+1.4*S(23*t+1)); T = lambda a, z: teinte(a, z, c); dy = 40*vt; hc = teinte('#54413b', NO, c)
    corps = f'M-132 40C-150 -60 -148 -170 -96 -{212+b-dy:.1f}C-60 -{232+b-dy*.6:.1f} 58 -{232+b-dy*.6:.1f} 94 -{212+b-dy:.1f}C146 -170 150 -60 134 40Z'; s = ''
    if c < 1: s += p('M-70 30C-150 -14 -214 26 -212 84Q-150 116 -40 104ZM70 30C150 -14 214 26 212 84Q150 116 40 104Z', RO)+p('M96 14C160 0 214 30 212 84Q150 116 60 104Q130 80 96 14Z', RF)+p('M-134 10C-144 60 -140 92 -132 112Q0 134 134 112C142 92 144 60 134 10Z', T(BL, '#a9c9e4'))+p('M40 30L62 124Q104 122 134 112C142 92 144 60 134 10Z', T(BM, '#86aed2'))+tr('M0 30V126', T(BF, '#6f9cc8'), 6)      # les cuisses rouges, les pans de la capote
    s += p(corps, T(BL, '#a9c9e4'))+clip(corps, p('M30 -260C66 -170 40 -60 74 60H190V-260Z', T(BM, '#86aed2'))+''.join(tr(f'M{x} -250C{x*1.25:.0f} -150 {x*1.3:.0f} -60 {x*1.3:.0f} 50', T(BM if x == 0 else BL if x < 40 else BM, '#6f9cc8'), 5) for x in (-70, -35, 0, 35, 70))+tr('M-84 -150C-104 -90 -104 -30 -96 40', BM, 7)+(p('M-160 -72Q0 -50 160 -72V-42Q0 -20 -160 -42Z', T('#6b4326', '#a9c9e4'), op=1-c)+p('M-17 -66H17V-28H-17Z', T('#b7a680', '#a9c9e4'), op=1-c) if c < 1 else ''))
    if c < 1: s += ''.join(p(f'M{sg*62} {-226+dy:.0f}Q{sg*112} {-222+dy:.0f} {sg*128} {-172+dy:.0f}L{sg*96} {-176+dy:.0f}Q{sg*88} {-202+dy:.0f} {sg*58} {-206+dy:.0f}Z', T(RO, '#a9c9e4' if sg < 0 else '#86aed2')) for sg in (-1, 1))      # les épaulettes
    te = p('M-30 -262H30V-206Q0 -190 -30 -206Z', PEAU)+el(-64, -302, 11, 19, PEAU)+el(64, -302, 11, 19, PEAUO)+p('M-60 -300C-66 -372 -34 -396 2 -396C40 -396 66 -368 60 -300C56 -262 34 -246 0 -246C-34 -246 -56 -262 -60 -300Z', hc)+p('M-26 -388C-18 -410 -4 -408 0 -400C8 -414 22 -408 24 -396C34 -402 42 -392 40 -380Z', hc)
    ba = p('M-62 -330C-30 -316 30 -316 62 -330L61 -296C30 -282 -30 -282 -61 -296Z', '#fff8e8')+p('M-40 -286C-52 -262 -60 -250 -74 -240L-56 -236C-44 -250 -36 -266 -30 -284ZM-34 -286C-34 -262 -38 -244 -46 -228L-28 -230C-22 -248 -22 -268 -22 -284Z', '#fff8e8')
    q = 1-m; br = ''
    if m > 0:                                                                                   # les deux bras : la main glisse de la nuque à la tempe, puis passe devant lui
        w = min(1, q/.5); v = max(0, (q-.5)/.5); HX, HY = mix(mix(20, 80, w), 84, v), mix(mix(-338, -306, w), -120, v); EX, EY = mix(mix(134, 150, w), 104, v), mix(mix(-318, -236, w), -100, v)
        te += clip(f'M{-HX:.1f} -420H{HX:.1f}V-200H{-HX:.1f}Z', ba) if q > 0 else ''
        for sg in (-1, 1): co = T(BL if sg < 0 else BM, '#a9c9e4' if sg < 0 else '#86aed2'); br += tr(f'M{sg*94} {-184+dy}L{sg*EX:.1f} {EY+dy:.1f}L{sg*HX:.1f} {HY+dy:.1f}', co, 44)+g(f'translate({sg*HX:.1f} {HY+dy+(7 if sg > 0 else 0)*(1-w):.1f}) rotate({sg*mix(24, 70, w):.0f})', el(-sg*6, 0, 30, 16, PEAU if sg < 0 else PEAUO))
    else: te += ba
    te = g(f'translate(0 {-b+dy:.1f}) rotate({(5+4*S(2.4*t))*(1-vt):.1f} 0 -230)', te)
    return s+te+br if q < .5 else br+s+te


def lola_dos(t):
    """Elle, de dos, le voile qui tombe ; elle penche la tête vers lui."""
    b = 3*S(1.8*t+1); v = 7*S(1.5*t); s = p(f'M-112 40C-126 -50 -118 -150 -78 -{186+b:.1f}C-46 -{204+b:.1f} 46 -{204+b:.1f} 78 -{186+b:.1f}C118 -150 126 -50 112 40Z', BF)
    ve = p(f'M-58 -300C-60 -356 -30 -380 0 -380C32 -380 60 -356 58 -300C60 -240 84 -190 {100+v:.1f} -112C40 -84 -40 -84 {-100+v:.1f} -112C-84 -190 -60 -240 -58 -300Z', CR)
    ve += p(f'M14 -379C40 -374 60 -350 58 -300C60 -240 84 -190 {100+v:.1f} -112C80 -102 60 -96 40 -93C34 -180 40 -290 14 -379Z', OM)+tr(f'M-34 -262C-40 -200 -52 -160 {-60+v:.1f} -112M-4 -250C-4 -200 -6 -150 {-8+v:.1f} -104', OM, 7)
    return s+g(f'translate(0 {-b:.1f}) rotate({-6-4*S(1.6*t):.1f} 0 -190)', ve)


def drap14():
    s = p('M-10 1046C160 1004 330 1030 520 1020C740 1008 900 1036 1100 1010V2800H-10Z', CR)+p('M700 1016C820 1016 960 1032 1100 1010V2800H640C760 1900 690 1300 700 1016Z', '#eadfc6')
    return s+tr('M150 1100C260 1130 330 1200 350 1330M250 1086C360 1110 420 1150 470 1230M930 1090C830 1130 780 1210 770 1340M600 1090C590 1150 600 1200 640 1260', OM, 8)


def eux14(u): return g('translate(420 1040)', lui_dos(u))+g('translate(694 1036)', lola_dos(u))
def kepi14(x=948, y=1062, a=0): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f})', el(4, 2, 64, 10, OM)+kepi(0, 0, 1.15, -4))


def plan14(u):
    """L'hôpital, Paris à la fenêtre : tous deux de dos, assis au bord du lit. Rien d'autre."""
    OPT['15'] = 'mur'; s = dessin_drap((u-2.6)*1.03); OPT.pop('15'); z = mix(1.12, 1, 1-(1-_f(0, 2.1, u))**1.35)
    return g(f'translate(540 700) scale({z:.4f}) translate(-540 -700)', s+eux14(u)+drap14()+kepi14())
def plan15(u): return dessin_drap(u*1.03)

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
        r = q.choice((0, 1, 2, 1, 2)); c = q.uniform(230, 850); L = [(abs(xr(r, i, T)-c), i) for i in range(12) if (r, i) not in pris and not (r == 2 and i in (0, 1, 11)) and (150 if T < 5.2 else 400) < xr(r, i, T) < (930 if T < 5.2 else 800)]
        if L and not (3.2 < T < 4.3): i = min(L)[1]; pris.add((r, i)); TIRS2.append((T, r, i))
        T += q.choice((.2, .26, .32)) if T > .9 else .4
_tirs()


def socle(k, clair=OM):
    """Socle d'un soldat de plomb, vissé au rail : plateau épais, tranche, patte et boulon. Origine au-dessus du plateau."""
    return p('M-33 0H33L38 5V11H-38V5Z', clair)+p('M-38 6H38V12H-38Z', '#8f7f60')+p('M-9 12H9V22H-9Z', GS)+el(0, 17, 3.2, 3.2, NO)


def plomb(fig, x, y, k, sens=1, chute_=0., mire=True):
    """Le soldat et son socle ne font qu'un. chute_ : 0 debout, 1 couché ; il bascule autour du bord du plateau."""
    m = el(1, -58, 10, 10, CR)+el(1, -58, 6.5, 6.5, RO)+el(1, -58, 2.6, 2.6, CR) if mire else ''
    a = -88*chute_; return p(f'M{x-11*k:.0f} {y-6:.0f}h{22*k:.0f}v14h{-22*k:.0f}Z', '#8f7f60')+g(f'translate({x:.1f} {y-10*k:.1f}) scale({k*sens:.2f} {k})', g(f'rotate({a:.1f} -36 9)', p('M-33 0H33L38 5V11H-38V5Z', OM)+p('M-38 6H38V12H-38Z', '#8f7f60')+fig+m))


def cible(r, i, T):
    y, k, sp, v = RAILS[r]; k = k*.94; x = xr(r, i, T)
    if not -160 < x < 1240: return ''
    h = next((a for a, b, c in TIRS2 if (b, c) == (r, i)), None); f = 0
    if h is not None and T > h: w = T-h; f = (w/.24)**2 if w < .24 else 1-.14*abs(S(13*(w-.24)))*math.exp(-6*(w-.24))
    return plomb(soldat(0, fige=.62), x, y, k, 1 if v > 0 else -1, f)

def corde(T, hy=None):
    """La corde du rideau : elle pend là depuis le début du stand."""
    b = 5*S(1.9*T); hy = 890+4*S(1.3*T) if hy is None else hy
    return tr(f'M930 246Q{930+b:.1f} {hy*.6:.0f} {930+b*.5:.1f} {hy:.0f}', '#b7a680', 11)+tr(f'M930 246Q{930+b:.1f} {hy*.6:.0f} {930+b*.5:.1f} {hy:.0f}', OM, 6)+g(f'translate({930+b*.5:.1f} {hy:.0f}) rotate({-b:.1f})', p('M-11 0H11L15 34H-15Z', RO)+p('M-13 -6H13V4H-13Z', CR)+''.join(tr(f'M{x} 34v16', RF, 5) for x in (-10, 0, 10)))


def stand(T, bleu='', volet=0., hy=None):
    s = fond(BN)
    s += ''.join(el(x, y, 3.5, 3.5, CR) for x, y in ((40, 60), (160, 30), (420, 50), (640, 22), (900, 58), (1040, 26)))
    q17 = OPT.get('17', 1)
    if q17 < 1: s = p('M-10 60H1100V1400H-10Z', BN)
    d = p('M100 240H980V1090H100Z', BL)+el(790, 420, 108, 108, CR)+p('M60 640Q250 480 470 590T1020 520V1100H60Z', BM)+p('M60 800Q360 690 620 800T1020 740V1100H60Z', BF)
    for x, y, w in ((260, 360, 120), (560, 330, 90)): X = x+14*S(.8*T+x); d += p(f'M{X-w:.0f} {y}q20 -50 {w*.6:.0f} -40q40 -50 {w*.8:.0f} 0q60 -10 {w*.5:.0f} 40Z', '#dfe6ea')
    for r, (y, k, sp, v) in enumerate(RAILS):
        d += p(f'M100 {y+2}H980V{y+34}H100Z', '#2b2730')+p(f'M100 {y+2}H980V{y+10}H100Z', GS); o = (v*T) % 40; d += p('M60 '+f'{y+34}'+''.join(f'L{80+j*40+o-60:.0f} {y+34}l20 18' for j in range(26))+f'V{y+34}Z', '#2b2730')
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
    s += corde(T, hy); s = g(f'translate(0 {1420*(1-q17):.0f})', s) if q17 < 1 else s; toit = s; s = ''
    s += p('M-10 120H1090V250H-10Z', RO)+p('M-10 238H1090V252H-10Z', RF)
    s += ''.join(p(f'M{-10+i*100} 250h100l-50 54Z', CR if i % 2 else RF) for i in range(11))+p('M-10 128L540 34L1090 128Z', RF)+p('M60 126L540 46L1020 126Z', RO)
    s += ''.join(el(40+i*100, 184, 17, 17, CR if (int(T*6)+i) % 3 else OM) for i in range(11))
    if q17 < 1: s = g(f'translate(0 {-420*(1-q17):.0f})', s)
    s = toit+s; k17 = len(s)
    s += p('M-10 1088H1090V1140H-10Z', OM)+p('M-10 1130H1090V1146H-10Z', '#a08f6e')+p('M-10 1146H1090V1400H-10Z', RF)+''.join(p(f'M{i*180+10} 1172h150v230h-150Z', RO) for i in range(6))
    return s[:k17]+g(f'translate(0 {1420*(1-q17):.0f})', s[k17:]) if q17 < 1 else s


def plan17(u): z = 1+.012*u; return g(f'translate(540 640) scale({z:.3f}) translate(-540 -640)', stand(u, cible(2, 0, u).replace(RO, BL) if False else bleu_(u)))


def bleu_(T):
    """Le soldat bleu : il se baisse, le coup passe, il décolle ses pieds du socle et le socle reste vide."""
    y, k, *_ = RAILS[2]; k *= .94; x = xr(2, 0, T); v = T-3.1
    if v > 1.12: return plomb('', x, y, k, 1, 0, False)
    b = rampe(.36, .52, v)*(1-rampe(.86, 1.04, v)); mi = g(f'translate({-5*b+14*b:.1f} {25*b+2*b:.1f}) rotate({27*b:.1f} 1 -58)', el(1, -58, 10, 10, CR)+el(1, -58, 6.5, 6.5, RO)+el(1, -58, 2.6, 2.6, CR))
    return plomb(soldat(0, bardamu='uni', arme=None, fige=.62, bas=b)+mi, x, y, k, 1, 0, False)

def plan18(u):
    T = 3.1+u; y, k, *_ = RAILS[2]; b = bleu_(T); dev = ''; q = (u-.56)/.24
    if 0 < q < 1.4: X = -200+1500*q; b += p(f'M{X:.0f} {y-103*k:.0f}l-300 -7v14Z', CR)
    if u > 1.12:                                                                                # il enjambe le rail et file
        x0 = xr(2, 0, 4.22); w = rampe(1.12, 1.42, u); m = max(0, u-1.42)*270; X = x0+70*w+m; Y = mix(y-10*k, 1118, w)-64*S(PI*w)
        dev = (el(X, 1120, 40, 7, '#a08f6e') if w > .8 else '')+g(f'translate({X:.1f} {Y:.1f}) scale({k*.94}) rotate({7*S(PI*w):.1f})', soldat(m/k+30, bardamu='uni', arme=None, fige=.62-.4*S(PI*w) if w < 1 else None))
    s = stand(T, b)+dev; kz = douce(0, .5, u)*(1-douce(1.35, 2.25, u)); z = mix(1.037, 1.38, kz) if u < 1 else mix(1, 1.38, kz)
    return g(f'translate(540 {mix(640, 735, kz):.0f}) scale({z:.3f}) translate(-540 {-mix(640, 930, kz):.0f})', s)

def plan19(u):
    T = 5.4+u; k = RAILS[2][1]; tir = [(.75, 1.25), (1.45, 1.95), (2.15, 2.65), (2.8, 3.3)]; v = 0; b = 0
    for i, (a, c) in enumerate(tir): v += .25*sort(a, c, u); b += S(PI*_f(a-.16, c-.1, u))
    x1 = xr(2, 0, 4.22)+70+270*.88; X = min(888, x1+270*u); mar = X < 887
    noir = rampe(3.35, 4.1, u); pr = rampe(.42, .72, u); hy = mix(890+4*S(1.3*T), 1118-100*k+34*k*min(1, b)*.9, pr); s = stand(T, p('M0 0Z', GC), v*.985, hy)
    s += el(X, 1120, 46, 7, '#a08f6e')
    corps = soldat(X/k, bardamu='uni', arme=None, fige=None if mar else .7, bas=.55*min(1, b) if not mar else 0)
    s += g(f'translate({X:.1f} 1118) scale({k*.94})', corps)
    if pr > 0: ex, ey = X+6, 1118-70*k*(1-.1*min(1, b)); q = rampe(0, 1, pr); s += tr(f'M{ex:.0f} {ey:.0f}L{mix(ex+14, 930, q):.0f} {mix(ey+62, hy+12, q):.0f}', BF, 15)+el(mix(ex+14, 930, q), f'{mix(ey+62, hy+10, q):.0f}', 10, 10, PEAU)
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
    m = 0; fd = teinte(RF, BN, m); q21 = OPT.get('21', 0); s = '' if '21' in OPT else fond(fd); tb = 1+.018*S(21*u)
    s += '' if '21' in OPT else el(540, mix(560, 1150, m), 395*tb, 395*tb, RO)+el(540, mix(560, 1150, m), 300*tb, 300*tb, '#d9574f', op=.8*(1-m))
    sol = p('M-10 1090Q540 1040 1100 1090V1400H-10Z', NO)
    if OPT.get('21l') == 'sol': return g(f'translate(540 760) scale({1+.09*u:.3f}) translate(-540 -760)', sol)
    s += '' if '21' in OPT else sol
    q = 1
    if q > .02:                                                                                 # le lit sous la moustiquaire
        w = 6*S(2.6*u); b = tr('M540 300V520', CR, 5)+el(540, 524, 46, 12, OM)+p('M400 1030H690V1060H400ZM404 1060h14v60h-14ZM672 1060h14v60h-14Z', '#0f0d10')+p('M410 1032Q412 996 446 990H660Q684 996 684 1032Z', CR)
        b += p(f'M470 994Q500 {942+4*S(17*u):.0f} 560 {950+4*S(19*u):.0f}Q640 958 672 994Z', BL)+el(448, 976, 23, 21, PEAU)+p('M426 978Q424 950 446 952L458 946L462 960Q452 966 446 980Z', NO)
        b += p(f'M496 524H584Q{620+w:.0f} 800 {716+w:.0f} 1112H{364+w:.0f}Q{460+w:.0f} 800 496 524Z', CR, op=.42)+tr(f'M518 526Q{500+w:.0f} 820 {440+w:.0f} 1110M540 526V1110M562 526Q{580+w:.0f} 820 {640+w:.0f} 1110', CR, 5, .7)
        if OPT.get('21l') == 'lit': return g(f'translate(0 {1100*q21**2:.0f})', b)
        if '21l' not in OPT: s += b
    for i, (x, w, y, d) in enumerate(TOURS):
        cb = 26*(1-m); X = lambda f: x+cb*S(f*5+i*2); c = teinte(NO, BF if d else '#14304c', m); top = mix(-60, y, m)
        s += p(f'M{X(0)-20*(1-m):.0f} 1400C{X(.3):.0f} 1000 {X(.6):.0f} 500 {X(1):.0f} {top:.0f}H{X(1)+w:.0f}C{X(.6)+w+12*(1-m):.0f} 500 {X(.3)+w:.0f} 1000 {X(0)+w+24*(1-m):.0f} 1400Z', c)
        if m > .45: s += clip(f'M-10 {top-60:.0f}H1100V1400H-10Z', pile(x, w, y, 1290, rampe(.9, 1.2, u), c, i+3))
    o = 420*m+520*q21; ba = 4*S(2.4*u)
    for x, y, a, l in ((-30, 120, 18, 520), (40, 20, 48, 470), (-20, 330, -8, 380), (1110, 100, 165, 540), (1050, 0, 130, 470), (1100, 330, 190, 380), (420, -60, 62, 330), (700, -60, 112, 340)): s += palme(x, y-o*1.5, a+ba, l, NO)
    if m < .3: s += ''.join(g(f'translate({540+(150+i*40)*S(2.1*u+i*1.7):.0f} {640+120*C(2.9*u+i*2):.0f})', el(0, 0, 9, 5, NO)+tr(f'M0 0l-12 {-14*S(60*u+i):.0f}M0 0l12 {-14*S(60*u+i):.0f}M6 2l10 9', NO, 3)) for i in range(4))
    return g(f'translate(540 760) scale({1+.09*u:.3f}) translate(-540 -760)', s)


ARR = [(60, 170, 520), (250, 140, 640), (420, 120, 740), (560, 130, 690), (680, 130, 600), (860, 160, 540)]
def ville(u, dy=None, k=1., lum=1.):
    s = fond(BN)+el(540, 330, 120, 120, CR)
    for i, (x, w, y) in enumerate(ARR): s += tour(x, w, mix(1300, y, k)+(dy(i+4) if dy else 0), '#1a3f66' if False else BM, i+20, lum*.8, bas=1400)
    return s


SOL22, W22, T22 = -190, 860, 600                                                               # le sol sous l'œil, la demi-largeur entre façades, le bord du trottoir
def px22(X, Y, z): return 540+X/z, 1010-Y/z
def avenue(av, lum=1., cote=0):
    """Une avenue de New York, large, en vraie perspective. av : avancée de la caméra. Peu de fenêtres, grandes ; les tours s'éclaircissent au loin."""
    s = ''
    def quad(a, c): return p(poly([px22(*q) for q in a]), teinte(NO, c, lum) if lum < 1 else c)
    R = [(-1, .55, 1.3, 1500, 0), (1, .55, 1.2, 1180, 0), (-1, 1.3, 2.2, 2300, 0), (1, 1.2, 1.9, 1900, 0), (-1, 2.2, 3.2, 1750, 1), (1, 1.9, 2.8, 2750, 0), (1, 2.8, 4.1, 2150, 1), (-1, 3.2, 4.7, 3500, 1), (1, 4.1, 6.0, 3700, 2), (-1, 4.7, 7.0, 2900, 2), (1, 6.0, 9.5, 2700, 3), (-1, 7.0, 9.5, 3100, 3)]
    for n, (sg, a0, a1, Hh, ton) in sorted(enumerate(R), key=lambda e: -e[1][2]):
        if cote and sg != cote: continue
        z0, z1 = max(.34, a0-av), max(.36, a1-av); r = random.Random(n+40); X = sg*W22; c = ('#143150', '#1b426b', '#225381', '#2b6496')[ton]; fa = teinte(c, NO, .28); no_ = teinte(c, NO, .22)
        s += quad([(X, SOL22, z0), (X+sg*1500, SOL22, z0), (X+sg*1500, Hh, z0), (X, Hh, z0)], fa)+quad([(X, SOL22, z0), (X, SOL22, z1), (X, Hh, z1), (X, Hh, z0)], c)
        s += quad([(X-sg*10, Hh-30, z0), (X-sg*10, Hh-30, z1), (X-sg*10, Hh+14, z1), (X-sg*10, Hh+14, z0)], teinte(c, BL, .5))                              # la corniche
        s += quad([(X, SOL22, z0), (X, SOL22, z1), (X, -10, z1), (X, -10, z0)], no_)                                                                     # le rez-de-chaussée
        nz = (5, 4, 3, 2)[ton]; ny = max(3, int((Hh-90)/(74*a0)))
        for b in range(ny):
            Ya = 50+b*(Hh-110)/ny; Yb = Ya+(Hh-110)/ny*.56
            for a in range(nz):
                q = r.random(); za, zb = z0+(z1-z0)*(a+.22)/nz, z0+(z1-z0)*(a+.78)/nz
                if px22(X, Ya, za)[1] > -40: s += quad([(X, Ya, za), (X, Ya, zb), (X, Yb, zb), (X, Yb, za)], '#ffe6ad' if q < .27 else no_)
            for a in range(3):                                                                 # la façade tournée vers nous, quand elle dépasse sa voisine
                q = r.random(); xa = X+sg*(70+a*230)
                if px22(xa, Ya, z0)[1] > -40 and abs(xa)/z0 < 620: s += quad([(xa, Ya, z0), (xa+sg*140, Ya, z0), (xa+sg*140, Yb, z0), (xa, Yb, z0)], '#ffe6ad' if q < .22 else teinte(fa, NO, .3))
    return s


TR22 = [(0, -790), (7, -664), (17, -664), (17, -610), (34, -610), (34, -540), (54, -540), (54, -440), (74, -440), (74, -330), (92, -330), (92, 0)]
def tour22(u, lum=1., fen=1.):
    """La grande tour. fen : ses fenêtres s'allument (0 à 1)."""
    t = p(poly([(-x, y) for x, y in TR22]+TR22[::-1]), BM)+p('M20 0V-600H34V-540H54V-440H74V-330H92V0Z', teinte(BM, BF, fen)); r = random.Random(2)
    t += ''.join(p(f'M{x} {-40-b*36}h11v22h-11Z', teinte(BM, '#ffeec4' if r.random() < .6 else BF, fen)) for b in range(15) for x in range(-78, 80, 23) if abs(x+5) < (84 if b < 8 else 62 if b < 11 else 40 if b < 14 else 24)) if fen > 0 else ''
    return g(f'translate(540 1030) scale({1+.05*u:.3f})', vers(t, NO, 1-lum) if lum < 1 else t)


def chaussee(u, lum=1., entree=0., ecart=0.):
    """La chaussée, dans la même perspective que les façades ; Bardamu y marche seul, minuscule, face à la lune."""
    av = .34*u; q = lambda *P: poly([px22(X, SOL22, max(.42, z)) for X, z in P]); W, T_ = W22+20, T22
    s = p(q((-W, .42), (W, .42), (W, 60), (-W, 60)), GS)+p(q((-T_-26, .42), (T_+26, .42), (T_+26, 60), (-T_-26, 60)), '#9a93a0')+p(q((-T_, .42), (T_, .42), (T_, 60), (-T_, 60)), '#1c2c3e')
    s += p(q((-150, .42), (150, .42), (150, 60), (-150, 60)), '#2b4764')                        # la lune sur la chaussée
    for i in range(14):
        z = .3+i*.52-av
        if z+.2 > .43 and not 1.7 < z+av < 2.6: s += ''.join(p(q((x-9, z), (x+9, z), (x+9, z+.22), (x-9, z+.22)), '#d8cba9') for x in (-300, 300))
    z = 2.05-av; s += ''.join(p(q((x, z), (x+62, z), (x+62, z+.42), (x, z+.42)), '#d8cba9') for x in range(-560, 520, 118))              # un passage pour piétons
    for z in (7.2, 4.9, 3.4, 2.4, 1.72):
        z -= av
        for sg in (-1, 1):
            x, y = px22(sg*(T_+70), SOL22, z); x += sg*ecart; k = 1/z; s += p(f'M{x-6*k:.1f} {y:.1f}V{y-330*k:.1f}H{x+6*k:.1f}V{y:.1f}Z', NO)+p(f'M{x-15*k:.1f} {y:.1f}h{30*k:.1f}v{-22*k:.1f}h{-30*k:.1f}Z', NO)+el(f'{x:.1f}', f'{y-345*k:.1f}', f'{25*k:.1f}', f'{25*k:.1f}', '#fff1cf')
    zb = mix(1.42, .62, entree); x, y = px22(0, SOL22, zb); k = 1.12*1.42/zb; s += p(f'M{x-8*k:.1f} {y-2:.1f}H{x+8*k:.1f}L{x+26*k:.1f} {y+112*k:.1f}H{x-26*k:.1f}Z', '#14202e')+g(f'translate({x:.1f} {y:.1f}) scale({k})', lui3(90, 81.8*u-150*entree, sac=False))
    return vers(s, NO, 1-lum) if lum < 1 else s


def nuages22(u, e=0.): return ''.join(p(f'M{X-w:.0f} {y}Q{X-w*.5:.0f} {y-26} {X:.0f} {y-14}Q{X+w*.6:.0f} {y-30} {X+w:.0f} {y}Q{X:.0f} {y+12} {X-w:.0f} {y}Z', '#1a3657') for X, y, w in ((300+20*u-700*e, 300, 190), (800+20*u+700*e, 420, 210)))


def plan22(u):
    """New York, la ville debout : on avance dans une avenue très large, la lune entière au bout ; lui, seul au milieu."""
    return fond(BN)+el(540, 330, 150, 150, CR)+nuages22(u)+tour22(u)+avenue(.34*u)+chaussee(u)

def bielle(u, am, w0=9.5): return lambda i: am*S(w0*u+i*2.1)


def usine(u, am, w0=9.5):
    dy = bielle(u, am, w0); s = ville(u, dy, 1, 1-.4*_f(0, .5, u))
    for i, (x, w, y, d) in enumerate(TOURS):
        c = BF if d else '#14304c'; D_ = dy(i); s += pile(x, w, y+150, 880, 1, c, i+3, D_)+p(f'M{x-8} {870+D_:.0f}h{w+16}v46h{-w-16}Z', GS)+p(f'M{x-8} {870+D_:.0f}h{w+16}v12h{-w-16}Z', '#a39ca6')
        cx, cy = x+w/2, 1110; a = w0*u+i*2.1; bx, by = cx+62*C(a), cy+62*S(a); s += el(cx, cy, 116, 116, NO)+''.join(g(f'translate({cx} {cy}) rotate({math.degrees(a)+k*30:.0f})', p('M-16 -132H16V-100H-16Z', NO)) for k in range(12))+el(cx, cy, 84, 84, RF)+tr(f'M{cx:.0f} {910+D_:.0f}L{bx:.0f} {by:.0f}', '#a39ca6', 30)+el(bx, by, 24, 24, NO)+el(bx, by, 10, 10, CR)+el(cx, cy, 20, 20, CR)
    s += p('M-10 1210H1100V1262H-10Z', NO)+''.join(p(f'M{(i*70-260*u) % 1190-60:.0f} 1216h34l-14 40h-34Z', GS) for i in range(17))+''.join(el(20+i*110, 1282, 26, 26, GS)+tr(f'M{20+i*110} 1282l{24*C(-9*u):.0f} {24*S(-9*u):.0f}', NO, 7) for i in range(11))+p('M-10 1312H1100V1400H-10Z', GR)
    return s


def auto(c=RO, o=RF):
    """Une carrosserie des années vingt, 300 de large."""
    r = ''.join(el(x, -34, 40, 40, NO)+el(x, -34, 22, 22, OM)+''.join(tr(f'M{x} -34l{20*C(a*PI/3):.0f} {20*S(a*PI/3):.0f}', NO, 4) for a in range(6))+el(x, -34, 6, 6, NO) for x in (-92, 96))
    return p('M-150 -44V-96Q-150 -104 -140 -104H-112V-196Q-112 -206 -102 -206H22Q32 -206 34 -196L40 -108H128Q146 -106 148 -88V-44Z', c)+p('M-150 -60H148V-44H-150Z', o)+p('M-98 -190H-46V-120H-98ZM-32 -190H20L25 -120H-32Z', '#cfe0ec')+p('M-122 -214H44V-200H-122Z', NO)+p('M128 -112h22v30h-22Z', '#ffeec4')+tr('M-39 -196V-60', o, 5)+r


def engrenage(x, y, r, n, a, c, o): return g(f'translate({x} {y}) rotate({a:.1f})', ''.join(g(f'rotate({k*360/n:.1f})', p(f'M{-r*.13:.0f} {-r*1.16:.0f}H{r*.13:.0f}L{r*.19:.0f} {-r*.9:.0f}H{-r*.19:.0f}Z', c)) for k in range(n))+el(0, 0, r, r, c)+el(0, 0, r*.74, r*.74, o)+''.join(g(f'rotate({k*60})', p(f'M{-r*.08:.0f} 0V{-r*.8:.0f}H{r*.08:.0f}V0Z', c)) for k in range(6))+el(0, 0, r*.2, r*.2, NO))


def plan23(u):
    """Detroit : la presse tombe, une auto sort à chaque coup ; tous font le même geste."""
    P_ = .52; f = (u/P_) % 1; n = int(u/P_); bas = rampe(.10, .30, f)**2*(1-rampe(.46, .80, f)); co = (u-.30*P_) % P_; sec = amorti(co, 15, 11, 62) if u > .15 else 0
    s = fond(BN)+p('M-10 -10H1100V880H-10Z', '#16365a')
    for i in range(4): s += p(f'M{40+i*270} 60h190v300h-190Z', '#e7a35f' if False else RF)+p(f'M{40+i*270} 60h190v300h-190Z', RO, op=.35+.25*S(9*u+i))+tr(f'M{135+i*270} 60v300M{40+i*270} 160h190M{40+i*270} 260h190', BN, 9)
    s += engrenage(150, 560, 210, 14, 62*u, '#275d90', '#16365a')+engrenage(945, 600, 250, 16, -54*u, '#275d90', '#16365a')+engrenage(800, 250, 110, 10, 118*u, '#3a7cb8', '#16365a')+engrenage(330, 300, 90, 9, -140*u, '#3a7cb8', '#16365a')
    s += p('M-10 90H1100V126H-10Z', NO)+''.join(p(f'M{i*90-20} 90l18 0l-26 36h-18Z', GC) for i in range(14))
    pas = 460; d = (n+rampe(.55, 1, f))*pas                                                         # le tapis avance d'un cran entre deux coups
    s += p('M-10 1060H1100V1096H-10Z', GS)+p('M-10 1060H1100V1068H-10Z', '#a39ca6')+p('M-10 1096H1100V1180H-10Z', NO)+''.join(el((i*92-d) % 1196-50 if False else (i*92+d) % 1196-50, 1138, 30, 30, GS)+tr(f'M{(i*92+d) % 1196-50:.0f} 1138l{27*C(d/30):.0f} {27*S(d/30):.0f}', NO, 7) for i in range(13))
    for k in range(-2, 4):
        x = 540-k*pas+(d % pas if True else 0); fini = k < 0 or (k == 0 and (f > .30 and f < .55))
        x = 540+(-k)*pas+(rampe(.55, 1, f)*pas); fini = k < 0 or (k == 0 and f > .28)
        s += g(f'translate({x:.0f} 1060) scale(1.12)', auto() if fini else p('M-150 -26H150V0H-150Z', '#a39ca6')+p('M-150 -26H150V-18H-150Z', '#dfe3e2'))
    y = mix(520, 812, bas)                                                                          # la presse
    s += p(f'M452 -10H628V{y-120:.0f}H452Z', '#a39ca6')+p(f'M560 -10H628V{y-120:.0f}H560Z', GS)+p('M300 126H372V1060H300ZM708 126H780V1060H708Z', NO)+p('M300 126H318V1060H300ZM708 126H726V1060H708Z', GC)
    s += p(f'M330 {y-130:.0f}H750V{y:.0f}H330Z', '#2b2730')+clip(f'M330 {y-40:.0f}H750V{y:.0f}H330Z', p(f'M330 {y-40:.0f}H750V{y:.0f}H330Z', CR)+''.join(p(f'M{310+i*52} {y:.0f}l34 -40h26l-34 40Z', RO) for i in range(10)))+el(400, y-86, 15, 15, GS)+el(680, y-86, 15, 15, GS)+p(f'M470 {y-108:.0f}H610V{y-62:.0f}H470Z', RF)
    if 0 < co < .16 and u > .15: s += ''.join(p(eclat(x, 868, 90*(1-co*4), 34*(1-co*4), 8, 3+n), '#ffeec4') for x in (330, 750))
    s += p('M-10 1180H1100V1400H-10Z', '#0c1a2b')+p('M-10 1180H1100V1194H-10Z', GC)
    ge = rampe(.02, .24, f)*(1-rampe(.5, .85, f))                                                  # le levier : tous baissent le bras ensemble
    for x, b in ((130, 0), (330, 0), (540, 1), (750, 0), (950, 0)):
        an = math.radians(mix(-62, -8, ge)); hx, hy = x+58+92*C(an), 1262+92*S(an); s += tr(f'M{x+58} 1262L{hx:.0f} {hy:.0f}', '#a39ca6', 11)+el(hx, hy, 15, 15, RO)+p(f'M{x+30} 1250h56v110h-56Z', GS)+p(f'M{x+30} 1250h56v12h-56Z', '#a39ca6')
        fi = soldat(0, bardamu=True, arme=None, fige=1.05, bas=.42*ge); k = 2.55
        if not b: fi = fi.replace(BL, '#4d4751').replace(BF, '#37323a').replace(BM, '#5a535d').replace(BN, '#2b2730').replace('M-8 -86Q-11 -97 -6 -100L-3 -103L0 -101L4 -104L6 -101L10 -101Q11 -96 8 -94Q0 -96 -3 -87Z', 'M-9 -90Q-10 -101 1 -102Q11 -101 11 -92L15 -90L-9 -89Z')
        sx, sy = x-30+k*(-5*.42*ge+12*.42*ge), 1356-72*k+k*30*.42*ge; s += el(x-30, 1358, 62, 9, '#071220')+g(f'translate({x-30} 1356) scale({k})', fi)+tr(f'M{sx:.0f} {sy:.0f}L{(sx+hx)/2+4:.0f} {(sy+hy)/2+16:.0f}L{hx:.0f} {hy:.0f}', BM if b else '#5a535d', 18)+el(hx, hy, 12, 12, PEAU)
    return g(f'translate({sec*.5:.1f} {sec:.1f})', s)

LET.update({'T': 'M0 0H98V27H64V126H34V27H0Z', 'G': 'M54 -2Q90 -2 99 34L70 42Q66 26 53 26Q30 26 30 62Q30 100 54 100Q70 100 71 84H52V60H100V80Q98 128 53 128Q0 128 0 62Q0 -2 54 -2Z', 'D': 'M0 0H46Q98 4 98 63Q98 122 46 126H0ZM29 26V100H44Q68 98 68 63Q68 28 44 26Z', 'C': 'M54 -2Q90 -2 99 38L70 45Q66 26 53 26Q30 26 30 62Q30 100 53 100Q67 100 70 80L99 87Q91 128 54 128Q0 128 0 62Q0 -2 54 -2Z',
            'P': 'M0 0H52Q92 2 92 42Q92 82 52 84H29V126H0ZM29 25V60H48Q63 58 63 42Q63 27 48 25Z', 'N': 'M0 126V0H28L70 70V0H98V126H70L28 56V126Z'})
def lettre(c, x, y, k, a, fd=CR): d = LET[c]; return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k:.3f}) translate(-50 -63)', f'<path d="{d}" fill="{NO}" stroke="{NO}" stroke-width="20" stroke-linejoin="round" fill-rule="evenodd" transform="translate(4 6)"/><path d="{d}" fill="{fd}" fill-rule="evenodd"/>')


def plan24(u):
    q24 = OPT.get('24', 1); hb = ['', '']; lt = OPT.get('24l', 0); co = [0, .06, .12, .18, .25, .31, .37]; n = 5; sec = sum(amorti(u-c, 20, 12, 70) for c in co)
    for i in range(n):                                                                         # pistons géants, haut contre bas
        w = 216; x = i*w; f = abs(S(PI*(u/.2+i*.5))); h = mix(250, 40, f)
        hb[0] += p(f'M{x+46} -10h124v{620-h:.0f}h-124Z', GS)+p(f'M{x+46} -10h40v{620-h:.0f}h-40Z', '#a39ca6')+p(f'M{x+6} {520-h:.0f}h204v110h-204Z', BN)+p(f'M{x+6} {520-h:.0f}h204v22h-204Z', BM)
        hb[1] += p(f'M{x+46} 1400V{760+h:.0f}h124V1400Z', GS)+p(f'M{x+46} 1400V{760+h:.0f}h40V1400Z', '#a39ca6')+p(f'M{x+6} {740+h:.0f}h204v110h-204Z', RF)+p(f'M{x+6} {740+h:.0f}h204v22h-204Z', RO)
        if f > .9 and q24 >= 1: hb[1] += p(eclat(x+108, 685, 100, 40, 9, i), CR)
    s = fond(BL)+hb[0]+hb[1] if q24 >= .985 else g(f'translate(0 {-760*(1-q24):.0f})', p('M-10 -900H1100V686H-10Z', BL)+hb[0])+g(f'translate(0 {760*(1-q24):.0f})', p('M-10 684H1100V2300H-10Z', BL)+hb[1])
    for (c, x, y, a), t0 in zip((('T', 190, 430, -9), ('A', 420, 500, 5), ('G', 660, 420, -4), ('A', 890, 500, 8), ('D', 300, 860, -6), ('A', 545, 930, 4), ('C', 790, 860, 9)), co):
        if '24m' not in OPT and u >= t0-1e-6 and (q24 >= 1 or lt > 0): e = sort(t0-.03, t0+.08, u); s += lettre(c, x+sec*.4, y+sec*(1 if x % 20 else -1)+1500*lt**2, 2.05*mix(1.7, 1, e), a+sec*.25+(x-540)*.12*lt)
    return g(f'translate(0 {sec*.5:.1f})', s)


# ------------------------------------------------------------ 25 : un pas devant
def casquette(c='#8a7a6a'): return p('M-9 -91Q-12 -101 -2 -102Q9 -102 10 -94L10 -91Z', c)+p('M7 -94L18 -91L17 -88L7 -90Z', c)
def _rob(d, fige=None):
    s = vers(soldat(d, bardamu=True, arme=None, fige=fige), NO, 0).replace(BL, GS).replace(BM, '#565059').replace(BF, '#3d3841').replace(BN, NO)
    s = s.replace('M-8 -86Q-11 -97 -6 -100L-3 -103L0 -101L4 -104L6 -101L10 -101Q11 -96 8 -94Q0 -96 -3 -87Z', 'M-8 -85Q-10 -94 -6 -95L3 -94L-3 -87Z')
    i = s.rindex('</g>'); return s[:i]+casquette()+s[i:]


def plan25(u): return banlieue(47.9+u)


# ------------------------------------------------------------ 26 : le médecin des pauvres
def maison(x, y, k, c, lum, g_=0, toit=RF):
    """Pavillon vu de trois quarts : deux murs, un toit, une cheminée. (x, y) : l'angle avant au sol."""
    f, o, t1, t2 = c; r = random.Random(g_); fe = teinte('#0c1c2e', '#ffe9b0', lum)
    s = p('M0 0L-120 -34V-150L0 -128Z', f)+p('M0 0L74 -30V-150L0 -128Z', o)+p('M-134 -148L-52 -232L40 -228L0 -122Z', t1)+p('M0 -122L40 -228L88 -148Z', t2)+p('M-60 -214V-268H-34V-222Z', o)+p('M-34 -222V-268L-24 -264V-224Z', f)
    s += p('M-98 -58L-64 -49V-100L-98 -107Z', fe)+p('M-46 -44L-18 -36V-92L-46 -98Z', fe)+tr('M-81 -54V-104M-32 -40V-95', o, 4)+p('M22 -11L50 -22V-92L22 -82Z', teinte('#0c1c2e', CR, .25*lum))
    return g(f'translate({x:.0f} {y:.0f}) scale({k})', s)


def mere(t):
    """Une femme debout, un châle serré ; profil vers la gauche, 100 de haut."""
    b = .6*S(1.7*t); return p('M-8 -10H-1V0H-13ZM2 -10H9V0H-3Z', NO)+p('M-9 -76Q0 -82 9 -76L12 -50L17 -8H-15L-10 -50Z', '#4d4751')+p('M2 -78Q8 -78 9 -76L12 -50L17 -8H5Z', '#37323a')+g(f'translate(0 {b:.1f})', el(-1, -88, 7.5, 8.5, PEAU)+p('M-9 -88L-12 -85L-8 -84Z', PEAU)+p('M-6 -95Q4 -101 8 -92Q12 -92 12 -86Q10 -82 6 -84L2 -80Q4 -90 -6 -95Z', '#5a3a2c')
         + p('M-10 -78Q0 -84 11 -76L14 -50Q4 -40 -6 -48L-13 -58Z', RF)+p('M3 -80Q9 -79 11 -76L14 -50Q9 -45 4 -44Z', '#651a26')+tr('M4 -72L-4 -58L-11 -64', RF, 7)+el(-12, -65, 3.2, 3.2, PEAU))


def passant(i, d, fige=None):
    """Quelqu'un dans la file : manteau, coiffure et taille varient. Tourné vers la droite, 100 de haut."""
    if i % 5 == 1: return g('scale(-1 1)', mere(d*.05+i))
    c1, c2, c3 = (('#6b4a38', '#4a3228', '#5a3d2f'), ('#4d4751', '#2b2730', '#3d3841'), ('#8a2230', '#4a1a24', '#651a26'), ('#46617a', '#26384a', '#38506a'))[i % 4]
    f = soldat(d, bardamu=True, arme=None, fige=fige).replace(BL, c1).replace(BF, '#26232b').replace(BM, c3).replace(BN, NO)
    f = f.replace('M-8 -86Q-11 -97 -6 -100L-3 -103L0 -101L4 -104L6 -101L10 -101Q11 -96 8 -94Q0 -96 -3 -87Z', 'M-8 -85Q-10 -94 -6 -95L3 -94L-3 -87Z'); j = f.rindex('</g>')
    tete = casquette(('#8a7a6a', '#4d4751', '#6b4a38')[i % 3]) if i % 3 else p('M-15 -95H17V-91H-15Z', NO)+p('M-9 -110Q0 -115 10 -110V-94H-9Z', NO)+p('M-9 -99H10V-95H-9Z', c1)
    f = f[:j]+tete+p('M-9 -80Q0 -74 10 -79V-72Q0 -68 -10 -73Z', (RO, CR, BL)[i % 3])+f[j:]
    return f+(tr('M17 -44L22 0M12 -45H20', '#6b4a38', 4) if i % 4 == 2 else '')


VX, VY, FO = 720, 700, 900                                                                     # la ruelle est en vraie perspective : X à droite, Y en haut, Z au loin, en mètres
def q26(X, Y, Z): Z = max(.9, Z); return VX+FO*X/Z, VY-FO*(Y-1.5)/Z
def ombre_(f):
    """Silhouette pleine ; seule l'écharpe garde sa couleur."""
    return re.sub(r'#[0-9a-fA-F]{6}', lambda m: {'#c8373a': '#c8373a', '#3a7cb8': '#3a7cb8'}.get(m[0], '#14253b'), f)


def lui3(th, d=None, sac=True, bras_=0., pose=0.):
    """Bardamu en volume : ses articulations tournent autour de l'axe du corps, puis se projettent. th en degrés : 0 = profil droit, 90 = de dos, 180 = profil gauche.
    d : distance parcourue (un cycle de deux pas = 72), None = debout. bras_ : la main libre se tend ; pose : 1 = il a fini de marcher, pieds joints. À 0, c'est exactement le dessin de soldat()."""
    c, s_ = C(math.radians(th)), S(math.radians(th)); X = lambda f, l=0: f*c+l*s_; m = d is not None; pose = pose if m else 1; a = 2*PI*(d or 0)/72; reb = 1.6*(1-C(2*a+.6))/2*(1-pose); ha = -44-reb-3.3*pose; L = []
    for q, l in ((.5, -1), (0, 1)):                                                           # les jambes ; l : -1 = gauche, 1 = droite
        if m:
            f = (d/72+q) % 1
            if f < .6: x, y, inc = mix(21.6, -21.6, f/.6), 0, -34*rampe(.42, .6, f)+14*(1-rampe(0, .09, f))
            else: w = (f-.6)/.4; x, y, inc = mix(-21.6, 21.6, w*w*(3-2*w)), 11*S(PI*w)**.8, mix(-34, 14, rampe(0, .85, w))
        else: x = y = inc = 0
        x, y, inc = mix(x, 4.5*l, pose), y*(1-pose), inc*(1-pose)
        ch = (x-(3 if inc < 0 else 0)*abs(S(math.radians(inc))), -6-y-(7*abs(S(math.radians(inc))) if inc < 0 else 0)); h = (0, ha); D_ = math.hypot(ch[0], ch[1]-ha); o = 21.2
        if D_ > 2*o-.3: ch = (ch[0]*(2*o-.3)/D_, ha+(ch[1]-ha)*(2*o-.3)/D_)
        ge = pli(h, ch, o, o, -1); lx = 5.2*l; col = teinte(BN, BF, (1+l*c)/2)
        pr = max(.36, abs(c))*(1 if c >= 0 else -1); so = g(f'translate({X(ch[0], lx):.1f} {ch[1]:.1f}) scale({pr:.3f} 1) rotate({-inc:.1f})', p('M-6 -3H5L14 3V6H-6Z', NO))
        L.append((l*c, tr(f'M{X(0, lx):.1f} {ha:.1f}L{X(ge[0], lx):.1f} {ge[1]:.1f}L{X(ch[0], lx):.1f} {ch[1]:.1f}', col, 12)+so))
    s = ''.join(e for _, e in sorted(L, key=lambda e: e[0])); bal = S(a+PI/2)*(1-pose); B = []
    for l in (-1, 1):
        porte = sac and l > 0; k = bal*-l*(.25 if porte else 1); e = math.radians(4+26*k); f = math.radians(18+34*max(0, k)+14*k); r = bras_ if l < 0 else 0
        e, f = mix(e, math.radians(48), r), mix(f, math.radians(82), r); lx = 12.5*l
        ex, ey = 15*S(e), -72+15*C(e); mx, my = ex+15*S(f), ey+15*C(f); w = teinte(BF, BM, (1+l*c)/2)
        t_ = tr(f'M{X(0, lx):.1f} -72L{X(ex, lx):.1f} {ey:.1f}L{X(mx, lx):.1f} {my:.1f}', w, 7.5)+el(f'{X(mx, lx):.1f}', f'{my:.1f}', 3.6, 3.6, PEAU)
        if porte:                                                                             # la sacoche, une boîte : son long côté dans l'axe du corps
            hw = math.hypot(13*c, 4.5*s_); hx = X(mx, lx); t_ = tr(f'M{hx-6.5*abs(c)-1:.1f} {my+8:.1f}Q{hx:.1f} {my-3:.1f} {hx+6.5*abs(c)+1:.1f} {my+8:.1f}', '#6b4326', 3)+p(f'M{hx-hw:.1f} {my+8:.1f}H{hx+hw:.1f}V{my+28:.1f}H{hx-hw:.1f}Z', '#8a5a3a')+p(f'M{hx-hw:.1f} {my+14:.1f}H{hx+hw:.1f}V{my+16.5:.1f}H{hx-hw:.1f}Z', '#6b4326')+t_
        B.append((l*c, t_))
    B.sort(key=lambda e: e[0]); co = lambda f0, de, la, sg: f0*c+sg*math.hypot(de*c, la*s_)
    corps = p('M'+'L'.join(f'{co(*v):.1f} {y}' for *v, y in ((0, 10, 12, -1, -78.5), (0, 5, 6, -1, -81), (0, 5, 6, 1, -81), (0, 10, 12, 1, -78.5), (.5, 12.5, 13, 1, -54), (.5, 14.5, 15, 1, -34), (.5, 14.5, 15, -1, -34), (.5, 12.5, 13, -1, -54)))+'Z', BL)
    if s_ > .35: corps += tr(f'M{X(-10):.1f} -58V-35', BF, 2.2, (s_-.35)/.65)                   # la fente du manteau, de dos
    ch1 = ((-8, -86), (-11, -97), (-6, -100), (-3, -103), (0, -101), (4, -104), (6, -101), (10, -101), (11, -96), (8, -94), (0, -96), (-3, -87)); ch2 = ((-7, -85), (-11.5, -96), (-7, -100.5), (-4, -103), (0, -101), (4, -103), (5.5, -101.5), (7, -100.5), (11.5, -96), (7, -85), (0, -78.5), (-7, -85))
    P_ = [(x*c+(x2 if c >= 0 else -x2)*s_, mix(y, y2, s_)) for (x, y), (x2, y2) in zip(ch1, ch2)]
    q_ = lambda i: f'{P_[i][0]:.1f} {P_[i][1]:.1f}'
    tete = el(f'{c:.1f}', -89, 7.5, 8.5, PEAU)+p(f'M{q_(0)}Q{q_(1)} {q_(2)}L{q_(3)}L{q_(4)}L{q_(5)}L{q_(6)}L{q_(7)}Q{q_(8)} {q_(9)}Q{q_(10)} {q_(11)}Z', NO)
    loin, pres = B
    return s+g(f'translate(0 {-reb:.1f})', loin[1]+corps+tete+pres[1])


# ---- La rue, la ruelle et le réverbère : UN seul lieu, UNE caméra (plans 24, 25 et 26 de la page). X à droite, Y en haut, Z au loin, en mètres.
# La rue longe les façades (Z = 1.2) ; la ruelle s'ouvre entre X = -2.7 et 2.3 ; au fond à droite une rue de traverse, d'où vient Robinson.
ZF, X0 = 1.2, -8.8                                                                             # le plan des façades ; la caméra au début du plan 24
def lisse(a, b, t): q = max(0, min(1, (t-a)/(b-a))); return q*q*q*(q*(6*q-15)+10)
def cumul(a, b, t):
    """L'intégrale d'un départ en douceur : 0 avant a, puis on rejoint la vitesse 1 en b."""
    q = max(0, min(1, (t-a)/(b-a))); return (b-a)*(q**3-q**4/2)+max(0, t-b)


VP = 270/(FO/4.681)                                                                            # leur pas, en mètres par seconde
def camera(t):
    """Elle suit les deux hommes, les dépasse, tourne dans la ruelle, longe la file, puis s'approche du réverbère. Toujours en avant."""
    T = t-47.9; e = lisse(5.25, 6.5, T); xa = X0+VP*T; q = lisse(2.0, 4.35, T); x = mix(xa, 0, q)+1.513*e
    p1 = lisse(3.0, 4.75, T); z = mix(-4.04, 0, p1)+.20*cumul(3.6, 4.75, T); z = mix(z, 4.33, e); return x, mix(mix(2.33, 1.5, p1), 1.92, e), z


def reverbere(P3, X, Z, h=3.72, on=1, cone=1., c=CR):
    """Le même réverbère partout ; renvoie la lumière et le poteau."""
    x, y, k = P3(X, 0, Z); k *= h/700; hal = p(f'M{x-26*k:.1f} {y-698*k:.1f}H{x+26*k:.1f}L{x+250*k:.1f} {y+10*k:.1f}H{x-250*k:.1f}Z', c, op=.24*cone)+el(x, y+12*k, 252*k, 42*k, c, op=.5*cone) if on > .5 else ''
    return hal, g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', tr('M0 0V-700', NO, 17)+p('M-30 0h60v-26h-60Z', NO)+p('M-34 -700L-24 -764H24L34 -700Z', c if on > .5 else GS)+p('M-32 -764L0 -794L32 -764ZM-30 -700h60v12h-60Z', NO))


BAT = []                                                                                       # les façades de la rue : (gauche, largeur, hauteur, teinte)
def _bat():
    r = random.Random(17); x = -15.3
    while x < -7.6: w = r.choice((1.22, 1.51, 1.8)); BAT.append((x, w, r.choice((3.73, 4.42, 5.0)), r.choice((BN, '#132c48')))); x += w+r.choice((0, 0, .35))
    BAT.extend([(x, -5.15-x, 4.6, '#132c48'), (-5.15, 2.45, 8.4, BN), (2.3, 3.2, 8.4, BN)])
_bat()


LUNE26 = (785, 250, 70)
FILE_Z = [7.3, 6.5, 5.75, 5.05, 4.4, 3.85, 3.35, 2.9, 2.5]
def banlieue(t):
    T = t-47.9; u = t-51.4; cx, cy, cz = camera(t); F = 900
    def P3(X, Y, Z): d = max(.12, Z-cz); return VX+F*(X-cx)/d, VY-F*(Y-cy)/d, F/d
    def quad(*P):                                                                              # coupé au plan de l'objectif
        o = []; n = .25
        for (a, b) in zip(P, P[1:]+P[:1]):
            da, db = a[2]-cz-n, b[2]-cz-n
            if da >= 0: o.append(a)
            if da*db < 0: k = da/(da-db); o.append(tuple(mix(i, j, k) for i, j in zip(a, b)))
        return poly([P3(*a)[:2] for a in o]) if len(o) > 2 else 'M0 0Z'
    R = lambda X0_, X1, Y0, Y1, Z: quad((X0_, Y0, Z), (X1, Y0, Z), (X1, Y1, Z), (X0_, Y1, Z))
    nuit = lisse(2.4, 4.2, T); s = fond(teinte('#0c1c2e', '#143457', nuit)); vue = cx > -5.6    # la ruelle n'est dessinée que lorsqu'elle peut se voir
    WL, WR = -2.7, 2.3; N_ = '#f2f5f4'; et = lambda n: 1-_f(.35+.42*n, .43+.42*n, u)            # les fenêtres s'éteignent une à une
    if vue:
        s += el(*LUNE26[:2], LUNE26[2], LUNE26[2], CR)
        for x, h, w in ((690, 235, 34), (775, 270, 38), (850, 200, 30)):
            s += p(f'M{x-w/2} 720L{x-w*.36} {690-h}H{x+w*.36}L{x+w/2} 720Z', '#2d5f8e')+p(f'M{x-w*.4} {690-h}h{w*.8}v14h-{w*.8}Z', RF)
            s += ''.join(el(f'{x+58*f:.0f}', f'{690-h-12-24*f:.0f}', f'{9+22*f*(1-f**4):.1f}', f'{7+10*f*(1-f**4):.1f}', '#3f739f', op=1-f**3) for f in [((u*.3+n/6) % 1) for n in range(6)])
        s += p('M-900 700H1700V1400H-900Z', '#bccfdc')+p(quad((-30, 0, .3), (-30, 0, 6.2), (-1, 0, 7.6), (3, 0, 6.6), (30, 0, 4.6), (30, 0, .3)), '#cfdde7')
        no = 0; s += p(R(-3.2, 2.9, 0, 3.0, 18), '#1f4c78')+p(quad((-3.4, 2.9, 18), (-3.0, 4.1, 18), (2.7, 4.1, 18), (3.1, 2.9, 18)), '#2d5f8e')+p(R(-3.1, 2.8, 4.0, 4.2, 18), N_)+''.join(p(R(x, x+.7, .9, 2.0, 18), c) for x, c in ((-2.1, '#0f2a47'), (-.9, '#ffd98a'), (.4, '#0f2a47'), (1.5, '#0f2a47')))    # la maison du fond
        def mur(X, Z0, Z1, H_, c): return p(quad((X, 0, Z0), (X, H_, Z0), (X, H_, Z1), (X, 0, Z1)), c)+p(quad((X, H_, Z0), (X, H_+.22, Z0), (X, H_+.22, Z1), (X, H_, Z1)), N_)
        def droite(Z0, Z1, H_, c):
            nonlocal no
            s = mur(WR, Z0, Z1, H_, c); n = int((Z1-Z0)/1.45)
            for i in range(n):
                z = Z0+.45+i*(Z1-Z0-.4)/n
                for y in (1.0, 3.0, 5.0):
                    if y+1.2 < H_: lu = (i*3+int(y)) % 7 == 3; no += lu; s += p(quad((WR, y, z), (WR, y+1.2, z), (WR, y+1.2, z+.75), (WR, y, z+.75)), teinte('#10263f', '#ffd98a', et(no % 5)) if lu else '#10263f')
            return s
        s += droite(13, 18, 5.2, '#1f4c78')+droite(9.6, 13, 7.2, '#1b426b')
        # la façade de la rue de traverse, de face : briques, deux rangs de fenêtres
        s += p(R(WR, 14, 0, 7.2, 9.6), '#173a60')+p(R(WR, 14, 7.2, 7.42, 9.6), N_)
        kb = P3(0, 0, 9.6)[2]
        if kb > 105:
            op = rampe(105, 160, kb)
            for j in range(18):
                y = P3(0, .2+j*.37, 9.6)[1]; s += tr(''.join(f'M{P3(WR+.12+i*.78+(j % 2)*.36, 0, 9.6)[0]:.1f} {y:.1f}h{.5*kb:.1f}' for i in range(6)), '#10263f', 5*kb/170, op)
        for x in (2.95, 4.75, 6.55):
            for y in (1.35, 4.1): s += p(R(x, x+1.05, y, y+1.6, 9.6), '#10263f')+tr(R(x, x+1.05, y+.8, y+1.6, 9.6)+R(x, x+.525, y, y+1.6, 9.6), '#245a8d', .05*kb)+p(R(x-.1, x+1.15, y-.14, y, 9.6), N_)
        for Z0, Z1, H_, c in ((13, 18, 5.6, '#2a639a'), (7.0, 13, 6.6, '#245a8d'), (ZF, 7.0, 7.8, '#2b689f')):
            s += mur(WL, Z0, Z1, H_, c); n = int((Z1-max(1.2, Z0))/1.5)
            for i in range(n):
                z = Z0+.4+i*(Z1-Z0-.3)/n
                for y in (3.3, 5.2) if Z0 < 13 else (1, 3):
                    if y+1.25 < H_ and not (Z0 == 7.0 and i == 0 and y < 4): lu = (i*5+int(y)) % 6 == 1; no += lu; s += p(quad((WL, y, z), (WL, y+1.25, z), (WL, y+1.25, z+.8), (WL, y, z+.8)), teinte('#12304f', '#ffd98a', et(no % 5)) if lu else '#12304f')+p(quad((WL, y-.12, z-.05), (WL, y, z-.05), (WL, y, z+.85), (WL, y-.12, z+.85)), N_)
        po = quad((WL, 0, 7.5), (WL, 2.7, 7.5), (WL, 2.7, 9.3), (WL, 0, 9.3)); s += p(po, '#fff1cf')+tr(po, RF, 9)
        s += p(quad((WL, 0, 7.4), (WL, 0, 9.4), (2.1, 0, 12.5), (2.1, 0, 5.2)), '#ffe3a0', op=.8)
        hal, pot = reverbere(P3, .334, 7.99, 3.75, 1, .8, '#ffeec4'); s += hal
        # l'enseigne
        if 6.2-cz > .6:
            (a, b, _), (c_, d, _) = P3(-2.461, 4.365, 6.2), P3(-.047, 3.426, 6.2); k = (d-b)/136
            s_ = tr(f'M{a-24*k:.1f} {b-22*k:.1f}H{c_+4*k:.1f}M{a+50*k:.1f} {b-22*k:.1f}V{b:.1f}M{c_-34*k:.1f} {b-22*k:.1f}V{b:.1f}', NO, 9*k)+p(f'M{a:.1f} {b:.1f}H{c_:.1f}V{d:.1f}H{a:.1f}Z', '#fff6e0')+tr(f'M{a+9*k:.1f} {b+9*k:.1f}H{c_-9*k:.1f}V{d-9*k:.1f}H{a+9*k:.1f}Z', RF, 4*k)+grave('MÉDECIN', (a+c_)/2, d-50*k, 36*k, RF, .12)
            ens = g(f'rotate({.9*S(2.3*u):.2f} {(a+c_)/2:.1f} {b-22*k:.1f})', s_)
        else: ens = ''
        # les gens, du plus loin au plus près
        pas = .3*sort(.35, 1.0, u)+.3*sort(1.5, 2.15, u); L = [(7.99, pot), (6.62, ens)]
        def omb(x, y, k): return p(f'M{x-9*k:.1f} {y-3:.1f}L{x+34*k:.1f} {y+20*k:.1f}h{22*k:.1f}L{x+9*k:.1f} {y-3:.1f}Z', '#8fb2cd')
        for i in range(9):
            a = i-pas*(i > 0); Z = float(np.interp(a, range(9), FILE_Z)); X = -1.42-.13*a-.4*lisse(5.25, 6.5, T)
            if Z-cz < 1.05: continue
            x, y, k = P3(X, 0, Z); k *= .0172*(.62 if i in (1, 5) else 1)
            if x > -60*k: L.append((Z, omb(x, y, k)+g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', ombre_(passant((4, 3, 2, 0, 5, 2, 7, 3, 4)[i], i*11+46*pas*(i > 0))))))
        # lui : il sort de chez lui, se tourne vers le premier malade ; puis il entend Robinson et se retourne
        q = min(1, max(0, (T-3.75)/1.2)); q = q-S(2*PI*q)/(2*PI)*.55; Xl = mix(-3.3, -.30, q); m = 0 < q < 1
        if q > 0:
            th = 180*lisse(4.8, 5.3, T)*(1-lisse(5.8, 6.35, T)); x, y, k = P3(Xl, 0, 7.7); k *= .0172; dm = (Xl+.30)/.0172
            dm = dm if m else None; f = omb(x, y, k)+g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', lui3(th, dm, pose=lisse(.72, .97, q), bras_=lisse(5.15, 5.4, T)*(1-lisse(5.65, 5.9, T))))
            xm = P3(WL, 0, 7.5)[0]; L.append((7.7, clip(f'M{xm:.1f} -10H2400V1700H{xm:.1f}Z', f) if Xl < -2 else f))
        # Robinson : il vient de la rue de traverse
        if T > 5.55:
            e = lisse(5.6, 7.15, T); Xr = mix(3.75, .577, e); x, y, k = P3(Xr, 0, 7.66); k *= .0172; L.append((7.66, omb(x, y, k)+g(f'translate({x:.1f} {y:.1f}) scale({-k:.3f} {k:.3f})', _rob(301-(Xr-.577)/.0172, fige=None if e < 1 else 1.1))))
        s += ''.join(e for _, e in sorted(L, key=lambda e: -e[0]))
        s += droite(ZF, 5.9, 7.6, '#1f4c78')
    # la rue : façades, trottoir, réverbères ; elle passe sous la caméra quand on tourne
    if cz < ZF-.4:
        if vue: s += p(R(-22, WL, 0, 14, ZF), teinte('#0c1c2e', '#143457', nuit))              # rien de la ruelle ne se voit entre deux maisons
        for x, w, h, c in BAT:
            if P3(x+w, 0, ZF)[0] < -20 or P3(x, 0, ZF)[0] > 1100: continue
            n = max(2, round(w/.72)); s += p(R(x, x+w, 0, h, ZF), c)+''.join(p(R(x+.17+a*(w-.2)/n, x+.17+a*(w-.2)/n+(w-.2)/n-.14, h-.29-j*1.1-.64, h-.29-j*1.1, ZF), '#0c1c2e') for a in range(n) for j in range(int(h/1.2)))
        yf = P3(0, 0, ZF)[1]
        if yf < 1400: s += p(f'M-10 {yf:.1f}H1100V1420H-10Z', '#16202c')+p(R(-40, 40, 0, 0, ZF)+f'M-10 {yf:.1f}H1100V{P3(0, 0, ZF-.2)[1]:.1f}H-10Z', BF)
        zb = -4.04+3.883; yb = P3(0, 0, zb)[1] if zb-cz > .3 else 2000
        lui_x, rob_x = X0+VP*T-2.34, X0+VP*T+.68; LP = []
        for i in range(-3, 4):                                                                 # la lampe s'allume quand Robinson arrive, et s'éteint dès que Bardamu l'a passée
            X = X0-2.03+i*2.92
            if X > -2.95: continue
            on = 1 if X-.35 < rob_x+.25 and X+.37 > lui_x else 0; x = P3(X, 0, ZF-.36)[0]
            if -900 < x < 1900: LP.append(reverbere(P3, X, ZF-.36, 3.79, on))
        s += ''.join(a for a, _ in LP)+''.join(b for _, b in LP)
        for X, f in ((lui_x, lambda d: lui3(0, d)), (rob_x, _rob)):
            x, y, k = P3(X, 0, -4.04+4.681); k *= .0172
            if x > -45*k and T < 4.2: s += el(x, y+2, 26*k, 3.4*k, '#0a0f16')+g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', f(VP*T/.0172))
        if yb < 1400: s += p(f'M-10 {yb:.1f}H1100V1420H-10Z', '#0a0f16')+''.join(p(quad((i*.65, 0, zb), (i*.65+.52, 0, zb), (i*.65+.52, 0, zb-.09), (i*.65, 0, zb-.09)), BF) for i in range(-22, 8))
    return s+neige(u)


def plan26(u): return banlieue(51.4+u)


def neige(u, n=120):
    r = random.Random(6); s = ''
    for i in range(n):                                                                         # la neige tombe
        z = r.uniform(.4, 1.5); x = (r.uniform(0, 1120)+26*S(1.1*u+i)*z) % 1120-20; y = (r.uniform(0, 1420)+190*z*u) % 1420-30; s += el(f'{x:.0f}', f'{y:.0f}', f'{4.2*z:.1f}', f'{4.2*z:.1f}', '#ffffff')
    return s

# ------------------------------------------------------------ 27 et 28 : le taxi, le coup
def bouquet(gun, t=0):
    """Origine : la main. gun : le canon sort des fleurs."""
    s = p('M-4 4L-10 20H2L5 6Z', '#fff8e8')+tr('M0 0L-6 14M4 2L-1 15', '#275d90', 2)
    c = p(f'M4 -9.6H{4+21*gun:.1f}V-5H4Z', '#8d8894')+p(f'M4 -6.6H{4+21*gun:.1f}V-5H4Z', GC)+p(f'M{1+21*gun:.1f} -11.6h2.6v2.4h-2.6Z', NO)+el(4+21*gun, -7.3, 1.1, 2.3, NO)+tr(f'M4 -9.6H{4+21*gun:.1f}', '#cfd3da', .9) if gun > .02 else ''
    r = random.Random(5); fl = ''
    for i, (x, y, q, cl) in enumerate(((-7, -9, 5.4, CR), (1, -15, 5.6, RO), (-3, -3, 5, BL), (9, -13, 5, CR), (8, -2, 5.2, RO), (2, -8, 5.8, CR), (-9, -16, 4.4, BL), (13, -7, 4.4, BL))):
        if gun > .02 and i in (3, 4, 7): y += (-5 if i == 3 else 6)*gun
        fl += g(f'translate({x} {y:.1f}) rotate({8*S(2*t+i):.1f})', ''.join(el(f'{q*.5*C(a*PI*.4):.2f}', f'{q*.5*S(a*PI*.4):.2f}', q*.52, q*.52, cl) for a in range(5))+el(0, 0, q*.3, q*.3, '#ffeec4' if cl != CR else RO))
    return s+g('translate(0 0)', ''.join(p(f'M{x} {y}q7 -7 13 0q-6 6 -13 0Z', '#3f7d6a' if False else '#5b95c9') for x, y in ((-16, -8), (6, -20), (8, 3), (-12, -19))))+c*(gun <= 0)+fl[:0]+(fl if gun < .02 else fl.replace('', '', 0))+c


def fiancee(t, marche=0, leve=0., gun=0.):
    """Robe rouge, voile court de mariée, un bouquet ; profil vers la droite, 100 de haut."""
    b = .8*abs(S(marche)); q = 2.4*S(marche); mx, my = mix(9, 24, leve), mix(-50, -63, leve)
    s = p(f'M{-7+q:.1f} -14L{-8+q:.1f} 0H{7+q:.1f}L{0+q:.1f} -5V-14ZM{3-q:.1f} -14L{2-q:.1f} 0H{17-q:.1f}L{9-q:.1f} -5V-14Z', NO)
    s += g(f'translate(0 {-b:.1f})', p('M-7 -96Q-20 -84 -21 -52L-6 -58Z', '#fff8e8')+p(f'M-9 -78Q0 -83 9 -77L8 -56L{15+q:.1f} -13H{-14+q*.5:.1f}L-8 -56Z', RO)+p(f'M-9 -78Q-4 -82 -1 -81L-2 -56L{-3+q*.5:.1f} -13H{-14+q*.5:.1f}L-8 -56Z', RF)+p('M-8 -58H9V-54H-8Z', NO)
         + el(1, -89, 7.2, 8.2, PEAU)+p('M7.4 -90L11.5 -87L7.6 -85Z', PEAU)+p('M-6 -82Q-11 -96 -1 -99Q9 -100 9 -92Q3 -94 1 -89Q1 -83 -3 -81Z', NO)+p('M-9 -97Q0 -105 9 -97L8 -93Q-1 -98 -8 -92Z', '#fff8e8')
         + g(f'translate({mx:.1f} {my:.1f})', bouquet(gun, t))+tr(f'M2 -73L{mix(4, 13, leve):.1f} -60L{mx:.1f} {my:.1f}', RF, 6)+el(mx, my, 3, 3, PEAU))
    return s


def plan27(u):
    """Robinson a rejoint Bardamu sous le réverbère de la ruelle ; derrière lui, sa fiancée, un bouquet ; le canon sort des fleurs."""
    s = banlieue(54.0+u); k = 4.6; Y = 1212
    f = sort(.75, 1.6, u); xf = mix(1240, 850, f); le = sort(1.35, 1.75, u); gu = sort(1.95, 2.2, u)
    s += p(f'M{xf-9*k:.1f} {Y-3}L{xf+34*k:.1f} {Y+20*k:.1f}h{22*k:.1f}L{xf+9*k:.1f} {Y-3}Z', '#8fb2cd')+g(f'translate({xf:.0f} {Y}) scale({-k} {k})', fiancee(u, 13*f, le, gu))
    z_ = douce(1.4, 2.15, u); bx, by = 850-24*k, Y-70*k; Z = mix(1+.02*u, 2.75, z_)*(1+.22*max(0, u-1.9))
    return g(f'translate({mix(540, 610, z_):.0f} {mix(700, 640, z_):.0f}) scale({Z:.3f}) translate({-mix(540, bx, z_):.0f} {-mix(700, by, z_):.0f})', s)

def plan28(u):
    s = fond('#0a0a0d'); e = sort(0, .13, u); sec = amorti(u, 26, 7, 60); fa = 1-rampe(.5, .78, u)
    s += p('M-10 900H1100V1400H-10Z', '#15141a')
    for j in range(6):
        y = 905+j*j*13+j*24
        for i in range(-1, 14): w = 90+j*16; s += tr(f'M{540+(i-6.5)*w+(j % 2)*w/2:.0f} {y}q{w/2-6:.0f} -12 {w-14} 0', '#2a2730', 7)
    ec = p(eclat(540, 430, 560*e+60, 280*e+40, 13, 4, .1*u), RO)+p(eclat(540, 430, 380*e+40, 210*e+30, 11, 7, -.1*u), RF)
    for c, x, a in (('P', 270, -9), ('A', 540, 3), ('N', 815, 9)): ec += lettre(c, 540+(x-540)*mix(.4, 1, e)+sec*.5, 430+sec, 2.55*mix(.5, 1, e), a)
    s += vers(ec, '#0a0a0d', 1-fa) if fa < 1 else ec
    r = random.Random(12)
    for i in range(30):                                                                          # le bouquet vole en pétales
        a = r.uniform(0, 2*PI); v = r.uniform(280, 900); X = 540+v*C(a)*sort(0, .7, u); Y = 470+v*.8*S(a)*sort(0, .7, u)+420*u*u; c = r.choice((CR, BL, CR, RO)); c = teinte(c, '#0a0a0d', 1-fa)
        s += g(f'translate({X:.0f} {Y:.0f}) rotate({r.uniform(-500, 500)*u+i*40:.0f}) scale({r.uniform(1.0, 1.9):.2f})', p('M0 0Q10 -20 30 -10Q34 8 14 12Q2 10 0 0Z', c))
    x = mix(420, 640, sort(.05, .72, u)); y = chute(u, 760, 1120, -300, 5200, .3); r = 520*sort(.05, .72, u)
    ca = g('scale(7.4) translate(0 92)', casquette('#a08a72')+p('M-9 -92H10V-90H-9Z', '#6b5a4a')); ca = g(f'translate({x:.0f} {y+34:.0f}) rotate({r-520:.0f} 0 -34)', ca)
    s += el(x+10, 1152, 96, 12, '#05080d')+(vers(ca, '#0a0a0d', 1-fa) if fa < 1 else ca)
    return s


# ------------------------------------------------------------ 29 : l'allumette
def fanal():                                                                                   # point exact où s'allume le bateau du plan 30
    a = douce(-1.1, 3.9, 0); y1 = mix(905, 1150, a); z = mix(.42, 1.12, a); return 540, y1-268*z, 15*z+3


def plan29(u):
    """Comme à la fin du livre : la nuit, l'eau, des péniches ; il marche seul sur le quai. Au loin, le fanal du remorqueur du plan 30."""
    fx, fy, fr = fanal(); n = rampe(.86, 1.36, u); s = fond('#0f2338')+el(210, 210, 74, 74, CR)
    r = random.Random(4); s += ''.join(el(r.uniform(0, 1080), r.uniform(20, 560), z, z, CR) for z in [r.choice((2.2, 3, 3.8)) for _ in range(40)])
    x = -30; r = random.Random(15)
    while x < 1100:                                                                              # l'autre rive
        w = r.choice((70, 92, 116)); h = r.choice((70, 110, 150)); s += p(f'M{x} 780V{740-h}l12 -26H{x+w-12}l12 26V780Z', '#1b426b')+p(f'M{x+w*.6:.0f} {716-h}v-24h14v24Z', '#1b426b')+''.join(p(f'M{x+14+q*24} {760-h+j*36}h11v16h-11Z', '#ffeec4' if r.random() < .22 else '#16365a') for q in range(int((w-20)//24)) for j in range(int(h//36))); x += w
    s += p('M-10 770H1100V1400H-10Z', '#275d90')+p('M-10 770H1100V786H-10Z', '#16365a')
    r = random.Random(9)
    for i in range(46): f = (i+r.random())/46; y = 800+330*f**1.2; w = 30+90*f; X = r.uniform(-60, 1100)+10*S(1.4*u+i); s += tr(f'M{X:.0f} {y:.0f}h{w:.0f}', r.choice((BL, '#1b426b', '#1b426b', BL)), 4+4*f)
    for i in range(9): w = 44*(1+.3*S(3*u+i*1.4)); s += tr(f'M{210-w:.0f} {806+i*22}h{2*w:.0f}', CR, 6)
    for i in range(7): w = 16*(1+.35*S(4*u+i)); s += tr(f'M{fx-w:.0f} {fy+26+i*20}h{2*w:.0f}', '#ffeec4', 5)
    # le remorqueur, minuscule, qui arrive ; une péniche amarrée
    s += g(f'translate({fx} {fy+36}) scale(.40)', p('M-150 -60Q0 -84 150 -60L110 6H-110Z', NO)+p('M-80 -124H80V-62H-80Z', '#2b2730')+p('M-22 -190H22V-120H-22Z', RF))+el(fx, fy, fr+16+2*S(8*u), fr+16+2*S(8*u), CR, op=.25)+el(fx, fy, fr, fr, CR)
    b = 3*S(1.7*u); s += g(f'translate(0 {b:.1f})', p('M640 1066Q650 952 690 944H1100V1080H650Z', NO)+p('M640 1066L646 1030H1100V1080H650Z', RF)+p('M676 944H1100V928H672Z', OM)+p('M850 930V846H1010V930Z', BM)+p('M836 850H1024V832H836Z', NO)+p('M876 866h44v40h-44ZM944 866h44v40h-44Z', '#ffeec4')+p('M1040 930V800H1062V930Z', NO)+tr('M720 940V800M720 806L840 926', OM, 5)+tr('M700 960H830', OM, 5))
    # le quai pavé, bitte et amarre
    s += p('M-10 1090H1100V1400H-10Z', '#3a3f4a')+p('M-10 1090H1100V1112H-10Z', '#8d8894')+p('M-10 1112H1100V1120H-10Z', '#23262e')
    for j in range(5): s += ''.join(tr(f'M{(i-1)*(96+j*14)+(j % 2)*50} {1150+j*50+j*j*5}q{40+5*j} -10 {80+11*j} 0', '#2b2f38', 6) for i in range(13))
    s += tr(f'M692 {964+b:.0f}Q700 1080 806 1116', OM, 7)+p('M780 1150V1108Q780 1092 806 1092Q832 1092 832 1108V1150Z', NO)+p('M768 1108H844V1122H768Z', GS)
    k = 4.0; X = 150+215*u; Y = 1262; s += el(X, Y+3, 92, 11, '#1b1d24')+g(f'translate({X:.1f} {Y}) scale({k})', homme(215*u/k+30))
    for i in range(12):                                                                          # il respire : la buée monte devant lui
        f = (u*.8+i/12) % 1; s += el(f'{X+14*k+64*f:.0f}', f'{Y-83*k-30*f+6*S(7*f+3*u):.0f}', f'{(5+30*f)*(1-f)**.8:.1f}', f'{(4+18*f)*(1-f)**.8:.1f}', '#8fb2cd', op=.55)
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
    s = '' if '31' in OPT else fond(ciel)+el(300, mix(470, 380, _f(0, 4, u)), 130, 130, RO)
    r = random.Random(11); x = -60
    for w, h in ((190, 330), (170, 420), (150, 290), (210, 240), (160, 220), (190, 300), (170, 400), (200, 330)):
        y = 760-h; c = '#a9c5d8' if h % 4 else '#8fb2cd'; s += p(f'M{x} 950V{y}L{x+22} {y-50}H{x+w-22}L{x+w} {y}V950Z', c)+''.join(p(f'M{x+22+a*(w-44)/3:.0f} {y+30+b*80}h{(w-44)/3-16:.0f}v46h{-(w-44)/3+16:.0f}Z', '#7ba3c2') for a in range(3) for b in range(3)); x += w-4
    s += '' if '31' in OPT else g('translate(0 -30)', store(u*.8))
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
