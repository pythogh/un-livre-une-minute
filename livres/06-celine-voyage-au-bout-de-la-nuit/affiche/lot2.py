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


def lola(t, marche=0):
    """Infirmière, de profil vers la droite, 100 de haut."""
    b = .8*abs(S(marche)); q = 2*S(marche)
    s = p(f'M{-7+q:.1f} -12L{-8+q:.1f} -1H{5+q:.1f}L{0+q:.1f} -5V-12ZM{3-q:.1f} -12L{2-q:.1f} -1H{15-q:.1f}L{9-q:.1f} -5V-12Z', NO)
    s += g(f'translate(0 {-b:.1f})', p(f'M-9 -78Q0 -84 9 -77L10 -54L{17+q:.1f} -10H{-15+q*.5:.1f}L-9 -54Z', CR)+p(f'M-9 -78Q-4 -82 0 -80L-1 -54L{-2+q*.5:.1f} -10H{-15+q*.5:.1f}L-9 -54Z', OM)+p('M-10 -56H11V-51H-10Z', RO)
         + p(f'M-11 -79Q0 -86 10 -78L7 -62Q-4 -56 -17 -58Z', BF)+tr('M2 -74L10 -60L17 -66', BF, 6)+el(18, -67, 3, 3, PEAU)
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


def plan14(u):
    z = 1+.03*u; k = douce(1.95, 2.6, u); s = salle()
    for sg in (-1, 1): s += g(f'translate({540+sg*520} 1110) scale({sg} 1)', tr('M-120 0V-190Q-120 -220 -90 -220H140M-120 -110H140', NO, 16)+p('M-104 -150Q20 -180 160 -160V-100H-104Z', CR))
    lum = .5+.5*S(7*u)*.1
    ph = 'M150 330L400 300V1180L150 1210ZM400 300H700V1180H400ZM700 300L950 330V1210L700 1180Z'
    s += el(550, 1200, 440, 26, BN)+p('M130 316H168V1240H130ZM932 316H970V1240H932Z', NO)
    s += p('M150 330L400 300V1180L150 1210Z', '#e9dcc0')+p('M400 300H700V1180H400Z', '#fbf3e2')+p('M700 300L950 330V1210L700 1180Z', '#e2d3b2')
    om = g('translate(470 1120) scale(1.0)', alite(u))+g(f'translate({850-14*rampe(.3, 1.5, u):.0f} 1130) scale({-4.7:.2f} 4.7) rotate({1.5*S(1.1*u)+4*rampe(1.0, 1.7, u):.2f})', lola(u))
    s += clip(ph, el(520, 640, 330+14*S(9*u), 380+14*S(9*u), '#fffaf0', op=.7)+tout(om, '#2f5276')+p('M264 748L346 740L346 758L262 768Z', '#7f9bb8'))
    s += tr('M400 296V1184M700 296V1184', NO, 14)+tr('M150 330L400 300H700L950 330M150 1208L400 1180H700L950 1208', NO, 14)
    cx, cy = mix(540, 545, k), mix(680, 860, k); zz = z*mix(1, 2.3, k)
    return g(f'translate(540 {mix(680, 720, k):.0f}) scale({zz:.3f}) translate({-cx:.0f} {-cy:.0f})', s)


def plan15(u): return dessin_drap(u*1.03)


# ------------------------------------------------------------ 16 : le paravent se replie
def lit_face(x, y, k, lui=False, t=0):
    s = p('M-92 -150Q0 -170 92 -150V-60H-92Z', CR)+(p('M-60 -196H60V-140H-60Z', '#e9dcc0'))
    if lui:
        s += p('M-46 -146Q-46 -214 0 -216Q46 -214 46 -146Z', BL)+p('M4 -216Q46 -214 46 -146H16Z', BM)+p('M-13 -224H13V-206Q0 -198 -13 -206Z', PEAU)
        s += g(f'rotate({3*S(2.2*t):.1f} 0 -214)', el(0, -248, 27, 31, PEAU)+p('M-28 -254Q-32 -290 -4 -291Q8 -301 18 -290Q32 -280 28 -254Z', NO)+p('M-29 -268L29 -262V-246L-29 -252Z', CR))
        s += p('M-96 -146Q-40 -164 0 -152Q50 -166 96 -146V-58H-96Z', CR)
    s += tr('M-100 0V-128Q-100 -146 -82 -146H82Q100 -146 100 -128V0M-100 -60H100', NO, 9)+''.join(tr(f'M{a} -146V-60', NO, 6) for a in (-60, -20, 20, 60))
    return g(f'translate({x:.0f} {y:.0f}) scale({k:.2f})', el(0, 2, 120, 12, BN)+s)


def plan16(u):
    f = sort(0, .3, u); z = mix(1.5, 1.0, sort(.02, 1.0, u)); s = fond(BM)
    s += p('M-10 -10H1100L760 430H320Z', BF)+p('M320 430H760V760H320Z', BL)+p('M-10 -10L320 430V760L-10 1190Z', BM)+p('M1100 -10L760 430V760L1100 1190Z', '#21517f')
    s += p('M-10 1190L320 760H760L1100 1190V1400H-10Z', '#cfdbe2')
    for i in range(-6, 7): s += tr(f'M{540+i*37} 760L{540+i*190} 1400', '#a9bfcd', 5)
    for y in (800, 860, 950, 1080, 1260): s += tr(f'M-10 {y}H1100', '#a9bfcd', 5)
    s = clip('M-10 -10H1100V1400H-10Z', s)+p('M-10 1190L320 760V744L-10 1160Z', BF)+p('M1100 1190L760 760V744L1100 1160Z', BF)
    v = 'M440 700V560C440 470 640 470 640 560V700Z'; s += p('M424 712V560C424 450 656 450 656 560V712Z', CR)+p(v, BN)+clip(v, el(585, 570, 34, 34, CR))+tr('M540 494V700M440 590H640', CR, 9)
    for a, b in ((.12, .30), (.42, .58), (.70, .84)):                                                 # fenêtres de côté, dans la fuite
        for sg in (-1, 1):
            X = lambda q: 540+sg*mix(550, 220, q); T = lambda q: mix(-10, 430, q)+mix(250, 60, q); B = lambda q: mix(1190, 760, q)-mix(430, 130, q)
            s += p(poly([(X(a), T(a)), (X(b), T(b)), (X(b), B(b)), (X(a), B(a))]), BN)+tr(poly([(X(a), T(a)), (X(b), T(b)), (X(b), B(b)), (X(a), B(a))]), CR, 9)
    for y, k, d in ((800, .42, 200), (872, .62, 290), (1000, 1.0, 455)):
        for sg in (-1, 1): s += lit_face(540+sg*d, y, k)
    s += lit_face(540, 1150, 1.42, True, u)
    s = g(f'translate(540 900) scale({z:.3f}) translate(-540 -900)', s)
    w = mix(290, 26, f); x = mix(150, 890, f)+60*rampe(.45, 1.4, u)+10*S(40*u)*math.exp(-9*u)            # accordéon
    for i in range(3):
        h = 26*(1 if i % 2 else -1)*f; s += p(f'M{x+i*w:.0f} {300+h:.0f}L{x+(i+1)*w:.0f} {300-h:.0f}V{1210-h:.0f}L{x+i*w:.0f} {1210+h:.0f}Z', ('#fbf3e2', '#e2d3b2', '#fbf3e2')[i])+tr(f'M{x+i*w:.0f} {300+h:.0f}V{1210+h:.0f}M{x+(i+1)*w:.0f} {300-h:.0f}V{1210-h:.0f}', NO, 12)
    m = rampe(.45, 1.4, u); xl = 830+190*m; s += el(xl, 1262, 100, 14, '#8fa9ba')+g(f'translate({xl:.0f} 1262) scale(5.1) rotate({-3*(1-m):.1f})', lola(u, 9*m))
    return s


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
    """La cible bleue, avant qu'elle ne s'en aille."""
    y, k, *_ = RAILS[2]; x = xr(2, 0, T); v = T-3.1; f = 1
    if T > 3.1: f = 1-.78*rampe(.42, .56, v)
    s = '' if v > 1.02 else g(f'translate({x:.1f} {y-14}) scale({k} {k*f:.3f}) translate(0 -6)', homme(0, fige=.3)+(el(1, -58, 10, 10, CR)+el(1, -58, 6.5, 6.5, RO)+el(1, -58, 2.6, 2.6, CR) if v < .42 else ''))
    return s+p(f'M{x-22*k:.0f} {y-5}h{44*k:.0f}v12h{-44*k:.0f}Z', GC)


def plan18(u):
    T = 3.1+u; y, k, *_ = RAILS[2]; b = bleu_(T); dev = ''
    q = (u-.52)/.26
    if 0 < q < 1.4: X = -200+1500*q; b += p(f'M{X:.0f} {y-58*k:.0f}l-300 -7v14Z', CR)                                 # le coup passe au-dessus
    if u > 1.02:
        x0 = xr(2, 0, 4.12); w = rampe(1.02, 1.3, u); m = max(0, u-1.3)*250; X = x0+44*w+m; Y = mix(y-6, 1118, w)-70*S(PI*w); dev = el(X, 1120, 40, 7, '#a08f6e')+g(f'translate({X:.1f} {Y:.1f}) scale({k} {k*mix(.45, 1, w):.2f})', homme(m/k+4, fige=.5 if w < 1 else None))
    s = stand(T, b)+dev; kz = douce(0, .5, u)*(1-douce(1.35, 2.25, u)); z = mix(1.037, 1.38, kz) if u < 1 else mix(1, 1.38, kz)
    return g(f'translate(540 {mix(640, 735, kz):.0f}) scale({z:.3f}) translate(-540 {-mix(640, 930, kz):.0f})', s)


def plan19(u):
    T = 5.4+u; k = RAILS[2][1]; tir = [(.75, 1.25), (1.45, 1.95), (2.15, 2.65), (2.8, 3.3)]; v = 0; b = 0
    for i, (a, c) in enumerate(tir): v += .25*sort(a, c, u); b += S(PI*_f(a-.16, c-.1, u))
    x1 = xr(2, 0, 4.12)+44+250*1.0; X = min(888, x1+250*u); mar = X < 887
    noir = rampe(3.35, 4.1, u); s = stand(T, p('M0 0Z', GC), v*.985)
    hy = 1118-105*k*(1-.0)+34*k*min(1, b)*.9; cor = tr(f'M930 250V{hy:.0f}M930 {hy:.0f}q8 40 -6 90', OM, 9)
    s += cor+el(X, 1120, 46, 7, '#a08f6e')
    corps = homme(X/k, fige=None if mar else .35)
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
        if m > .45: s += fenetres(x, w, y, 1240, i+3, rampe(.95, 1.2, u), c)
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
    k = sort(0, .5, u); s = ville(u, None, k)
    for i, (x, w, y, d) in enumerate(TOURS): s += tour(x, w, y+0*u, BF if d else '#14304c', i+3, 1)
    s += p('M-10 1210H1100V1400H-10Z', NO)+p('M-10 1210H1100V1226H-10Z', GC)+p('M420 1226L330 1400H760L664 1226Z', GR)
    s += p('M700 1262h200v84h-200Z', '#0a090b')+''.join(p(f'M{712+i*32} 1262h12v84h-12Z', GS) for i in range(6))+p('M694 1252h212v14h-212ZM694 1342h212v14h-212Z', GS)
    q = rampe(.25, .95, u); ch = _f(.95, 1.2, u); xp = mix(500, 800, q); yp = 1284+90*ch*ch-26*abs(S(PI*q*2.5))*(1-q); r = 34; a = 300*q
    pi = g(f'translate({xp:.0f} {yp:.0f}) scale({max(.14, abs(C(q*5.2))):.2f} 1) rotate({a:.0f})', el(0, 0, r, r, '#b58e3c')+el(0, 0, r-6, r-6, '#d9b765')+p('M-5 -16h10v32h-10Z', '#b58e3c'))
    s += clip('M-10 -10H1100V1306H-10Z', pi) if ch > 0 else pi
    m = 60*rampe(.35, 1.2, u); s += el(440+m, 1340, 62, 9, '#0a090b')+g(f'translate({440+m:.0f} 1340) scale(2.1)', homme(m/2.1+8, fige=None if m > .5 and u < 1.2 else .3))
    return g(f'translate(540 1360) scale({1.05-.036*u:.3f}) translate(-540 -1360)', s)


def bielle(u, am, w0=9.5): return lambda i: am*S(w0*u+i*2.1)


def usine(u, am, w0=9.5):
    dy = bielle(u, am, w0); s = ville(u, dy, 1, 1-.4*_f(0, .5, u))
    for i, (x, w, y, d) in enumerate(TOURS):
        c = BF if d else '#14304c'; D_ = dy(i); s += tour(x, w, y+150+D_, c, i+3, 1, 1, 900+D_)+p(f'M{x-8} {870+D_:.0f}h{w+16}v46h{-w-16}Z', GS)+p(f'M{x-8} {870+D_:.0f}h{w+16}v12h{-w-16}Z', '#a39ca6')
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
    s = vers(soldat(d, bardamu=True, arme=None, fige=fige), NO, 0).replace(BL, GS).replace(BF, '#3d3841').replace(BN, NO)
    s = s.replace('M-8 -86Q-11 -97 -6 -100L-3 -103L0 -101L4 -104L6 -101L10 -101Q11 -96 8 -94Q0 -96 -3 -87Z', 'M-8 -85Q-10 -94 -6 -95L3 -94L-3 -87Z')
    i = s.rindex('</g>'); return s[:i]+casquette()+s[i:]


ECART, V25 = 560, 330
def lampe_h(x, on, u, i):
    c = CR if on > .5 else GS; s = tr(f'M{x} 1130V430', NO, 17)+p(f'M{x-30} 1130h60v-26h-60Z', NO)+p(f'M{x-34} 430L{x-24} 366H{x+24}L{x+34} 430Z', c)+p(f'M{x-32} 366L{x} 336L{x+32} 366Z', NO)+p(f'M{x-30} 430h60v12h-60Z', NO)
    return s


def plan25(u):
    cam = V25*u; b = 270; fin = douce(2.75, 3.5, u); s = fond('#0c1c2e')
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
    for q, f, xx in ((cam, homme, b), (cam+ECART+20, _rob, b+ECART+20)): s += el(xx, 1150, 88, 11, '#0a0f16')+g(f'translate({xx:.0f} 1148) scale({k})', f((q)/k))
    s += p('M-10 1240H1100V1400H-10Z', '#0a0f16')+''.join(p(f'M{(i*150-cam) % 1350-140:.0f} 1240h120v12h-120Z', BF) for i in range(9))
    # la dernière lampe devient l'ampoule de l'escalier
    if fin > 0:
        X = min((a for a, on, i in L if a > b+80), default=800, key=lambda a: abs(a-830)); s = g(f'translate({mix(X, 540, fin):.0f} {mix(398, 236, fin):.0f}) scale({mix(1, 1.25, fin):.3f}) translate({-X:.0f} -398)', s)+p('M-10 -10H1100V1400H-10Z', '#0a0f16', op=.75*fin)
        s += g(f'translate({mix(X, 540, fin):.0f} {mix(398, 236, fin):.0f}) scale({mix(1, 1.25, fin):.3f})', p('M-34 32L-24 -32H24L34 32Z', CR))
    return s


# ------------------------------------------------------------ 26 : le médecin des pauvres
def plan26(u):
    s = fond('#0c1c2e'); a = rampe(0, .35, u); F = 236; y0 = 1230
    s += el(140, 210, 60, 60, CR, op=a)+p('M-10 1230H1100V1400H-10Z', '#0a0f16')
    for x, h in ((-60, 480), (930, 600)): s += p(f'M{x} 1240V{1240-h}h230V1240Z', BN)
    s += p('M130 1236V120H950V1236Z', '#3b3440')+p('M108 128L160 60H920L972 128Z', NO)+p('M760 62v-70h60v70ZM230 62v-54h46v54Z', NO)
    s += p('M372 1230V150H708V1230Z', '#1b1a22')
    # chemin : une volée par étage, il monte de deux étages
    pal = lambda n: (400 if n % 2 == 0 else 680, y0-n*F); q = .35+2.25*(.12*u+.88*_f(0, 2.6, u))*.98; n = int(q); f = q-n; x0, ya = pal(n); x1, yb = pal(n+1); fx = rampe(0, 1, f)*.25+f*.75
    X, Y = mix(x0, x1, f), mix(ya, yb, f)
    for e in range(5):                                                                         # deux chambres par palier
        for sd, xa in ((0, 152), (1, 728)):
            y = y0-e*F; pal_ = (e % 2 == 0) == (sd == 0); tq = e+0 if pal_ else e+.12; on = _f(0, .10, q-tq) if e > 0 else (1 if q > .1 else 0)
            c = teinte(BN, CR, on); s += p(f'M{xa} {y-F+26}h200v{F-42}h-200Z', c)
            w = teinte('#0c1c2e', '#4a5b70', on); m = e*2+sd
            if m % 4 == 0: s += tr(f'M{xa+30} {y-18}V{y-92}M{xa+170} {y-18}V{y-70}M{xa+30} {y-46}H{xa+170}', w, 9)+p(f'M{xa+36} {y-48}Q{xa+40} {y-78} {xa+80} {y-74}Q{xa+140} {y-78+3*S(9*u):.0f} {xa+168} {y-48}Z', w)+el(xa+54, y-84, 15, 14, w)
            elif m % 4 == 1: s += el(xa+110, y-112+2*S(3*u), 16, 17, w)+p(f'M{xa+84} {y-18}Q{xa+78} {y-92} {xa+110} {y-98}Q{xa+142} {y-92} {xa+138} {y-18}Z', w)+tr(f'M{xa+76} {y-18}V{y-120}', w, 8)
            elif m % 4 == 2: s += g(f'translate({xa+100} {y-22}) rotate({7*S(3*u):.1f})', p('M-56 -44H56L42 -6Q0 10 -42 -6Z', w)+p('M-56 -44Q-60 -86 -22 -84L-10 -44Z', w))
            else: s += p(f'M{xa+40} {y-70}h110v9h-110ZM{xa+50} {y-62}h9v44h-9ZM{xa+132} {y-62}h9v44h-9Z', w)+el(xa+94, y-80, 12, 9, w)+el(xa+30, y-104, 14, 15, w)+p(f'M{xa+10} {y-18}Q{xa+8} {y-86} {xa+32} {y-88}Q{xa+52} {y-80} {xa+50} {y-18}Z', w)
            s += tr(f'M{xa} {y-F+26}h200v{F-42}h-200Z', '#1b1a22', 9)
    for e in range(0, 4):                                                                      # les volées
        a0, b0 = pal(e); a1, b1 = pal(e+1); N = 9; d = f'M{a0} {b0}'
        for i in range(N): d += f'V{b0-(i+1)*F/N:.0f}H{a0+(i+1)*(a1-a0)/N:.0f}'
        s += p(d+f'L{a1} {b1+30}L{a0} {b0+26}Z', OM if e == n else '#6b6058')+p(f'M{min(a1, a1+(28 if a1 > 500 else -28))} {b1}h28v22h-28Z', OM if e == n else '#6b6058')+tr(f'M{a0} {b0-96}L{a1} {b1-96}', '#8d8072', 6)
    sw = 5*S(2*u); s += tr(f'M540 150L{540+sw:.0f} 206', NO, 5)+clip('M372 1230V150H708V1230Z', p(f'M{506+sw:.0f} 268H{574+sw:.0f}L900 1230H180Z', CR, op=.10))+g(f'translate({540+sw:.0f} 236)', p('M-34 32L-24 -32H24L34 32Z', CR))
    k = 1.36; sg = 1 if x1 > x0 else -1; pas = q*300/k*1.35
    s += g(f'translate({X:.0f} {Y-8:.0f}) scale({sg*k} {k})', homme(pas)+tr('M10 -66L18 -48', BF, 6)+p('M6 -46H34V-28H6Z', '#8a5a3a')+tr('M14 -46Q20 -54 26 -46', '#8a5a3a', 4))
    z = 1.0+.03*u; return g(f'translate(540 {680+20*u:.0f}) scale({z:.3f}) translate(-540 -680)', s)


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
    z = 1+.03*u; return g(f'translate(540 800) scale({z:.3f}) translate(-540 -800)', s+g(f'translate({vx:.1f} {vy:.1f})', t))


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
    x, y, r = fanal(); nn = '#0a0a0d'; al = sort(.1, .32, u); fin = rampe(.98, 1.36, u); s = fond(teinte(nn, NO, fin))
    R = 330*al*(1-fin)*(1+.03*S(23*u)); k = 4.6; X, Y = x-15*k, y+66*k
    sc = p('M-10 -10H1100V1400H-10Z', '#15202e')+p(f'M-10 {Y-4:.0f}H1100V1400H-10Z', '#1d2834')+tr(f'M700 {Y:.0f}V200', GC, 20)+g(f'translate({X:.0f} {Y:.0f}) scale({k})', homme(0, fige=1.2)+el(12, -65, 3.6, 3.6, PEAU))
    if R > 4:
        ro = lambda q, a0: poly([(x-20+q*R*(1+.035*S(5*b+3*u)+.03*S(8*b-5*u+a0))*C(b), y+30+q*R*(1+.035*S(5*b+3*u)+.03*S(8*b-5*u+a0))*S(b)) for b in [2*PI*i/90 for i in range(90)]])
        s += clip(ro(1.62, 1), vers(sc, nn, .80))+clip(ro(1.28, 2), vers(sc, nn, .52))+clip(ro(.92, 0), sc)
        for i in range(3):                                                                     # il respire
            f = (u*1.0+i/3) % 1; s += el(f'{x+70+150*f:.0f}', f'{y-110-50*f:.0f}', f'{(14+34*f)*(1-f):.0f}', f'{(10+22*f)*(1-f):.0f}', '#8fa3b5', op=.55) if u > .4 and fin < .4 else ''
    if u > .06:
        if u < .3: s += p(eclat(x, y, 74*S(PI*_f(.06, .3, u))+4, 22, 9, int(u*15)), CR)
        s += tr(f'M{x-6} {y+44}L{x} {y+12}', OM, 6, 1-fin) if fin < 1 else ''
        h = 62*al*(1-fin); s += p(f'M{x-19*al:.1f} {y+6:.1f}Q{x-20:.1f} {y-h*.6:.1f} {x+4*S(19*u):.1f} {y-r-h*1.5:.1f}Q{x+20:.1f} {y-h*.5:.1f} {x+19*al:.1f} {y+6:.1f}Z', RO) if h > 3 else ''
        s += el(x, y, r*al, r*al, CR)+(el(x, y, (34*.55+8)*fin, (34*.55+8)*fin, CR, op=.28) if fin > 0 else '')
    return s


def plan30(u): return dessin_aube(u*3.4/3.1)


# ------------------------------------------------------------ 31 : la tasse vide, au matin
def assis_face(t):
    """Assis au bord, de face, jambes dans le vide ; origine sous lui. 70 au-dessus, 40 dessous."""
    b = 6*S(2.3*t); c = -6*S(2.3*t+.6)
    s = tr('M-13 -41L-27 -20L-23 -1M13 -41L27 -20L23 -1', BM, 7)+el(-23, 0, 4, 3.5, PEAU)+el(23, 0, 4, 3.5, PEAU)
    s += p('M-14 -46Q0 -52 14 -46L16 -6H-16Z', BL)+p('M2 -49Q10 -49 14 -46L16 -6H5Z', BM)+p('M-6 -51H6L0 -40Z', CR)
    s += ''.join(tr(f'M{x} 4L{x+q:.1f} 33', BN, 9)+p(f'M{x+q-6:.1f} 31h12l1 8h-14Z', NO)+p(f'M{x-8.5} -12Q{x} -18 {x+8.5} -12L{x+8} 6Q{x} 11 {x-8} 6Z', BF) for x, q in ((-10, b), (10, c)))
    return s+g(f'rotate({4*S(.9*t):.1f} 0 -50)', el(0, -60, 9.5, 11, PEAU)+p('M-10 -61Q-12 -73 -6 -75L-3 -78L0 -75L4 -79L6 -75Q12 -72 10 -61Q5 -69 -10 -61Z', NO))


def plan31(u):
    z = 1+.012*u; Z, yr = 1.62, 470; niv = rampe(3.3, 4.0, u); ciel = CR
    s = fond(ciel)+el(300, mix(470, 380, _f(0, 4, u)), 130, 130, RO)
    r = random.Random(11); x = -60
    for w, h in ((190, 330), (170, 420), (150, 290), (210, 240), (160, 220), (190, 300), (170, 400), (200, 330)):
        y = 760-h; c = '#a9c5d8' if h % 4 else '#8fb2cd'; s += p(f'M{x} 950V{y}L{x+22} {y-50}H{x+w-22}L{x+w} {y}V950Z', c)+''.join(p(f'M{x+22+a*(w-44)/3:.0f} {y+30+b*80}h{(w-44)/3-16:.0f}v46h{-(w-44)/3+16:.0f}Z', '#7ba3c2') for a in range(3) for b in range(3)); x += w-4
    s += g('translate(0 -30)', store(u*.8))
    f = lambda q: g(f'translate(540 {yr+RY*Z:.1f}) scale({Z})', q)
    s += f(el(0, 372, 640, 236, NO)+el(0, 352, 640, 236, BL)+el(0, 352, 606, 216, 'none', BM, 5)+g('translate(-60 0)', el(0, 330, 372, 92, BM))+el(0, 312, 372, 92, OM)+el(0, 304, 372, 92, CR)+el(0, 304, 318, 74, 'none', BL, 7)+el(-30, 312, 176, 42, OM))
    corps = f'M{-RX} 0C{-RX+4} 150 -210 286 -140 300Q0 326 140 300C210 286 {RX-4} 150 {RX} 0Z'; bd = lambda c: p(f'M{-RX-10} 128Q0 300 {RX+10} 128V160Q0 334 {-RX-10} 160Z', c)+p(f'M{-RX-10} 172Q0 346 {RX+10} 172V180Q0 354 {-RX-10} 180Z', c)
    omb = 'M-90 -20C-150 120 -120 240 -40 320H-400V-20Z'
    c = tr('M296 72C420 34 452 120 392 182C352 222 290 226 254 208', OM, 40)+tr('M296 68C414 34 442 118 384 176C348 212 290 218 254 202', CR, 27)+p(corps, CR)+clip(corps, bd(BL)+p(omb, OM)+clip(omb, bd(BM)))+el(0, 0, RX, RY, CR)
    ix, iy = RX-20, RY-9; ded = f'M{-ix} 0a{ix} {iy} 0 1 0 {2*ix} 0a{ix} {iy} 0 1 0 {-2*ix} 0Z'
    d = el(0, 0, ix, iy, OM)+p(f'M{-ix} 0A{ix} {iy} 0 0 1 60 {-iy}L20 140H{-ix}Z', '#bfae8a')+el(0, 92, 214, 76, '#8a6a52')+el(0, 95, 200, 68, '#efe4cb')+el(20, 100, 90, 28, '#6b4a38')+el(26, 102, 66, 18, NO)
    if niv > 0: d += el(0, mix(100, 18, niv), mix(90, ix-5, niv**.6), mix(26, iy-3, niv**.6), NO)
    c += clip(ded, d)
    n = 15; av = 26*u+7; P = []                                                                  # la colonne tourne toujours
    pts = [(RX*.965*C(a), RY*.955*S(a)) for a in [2*PI*i/720 for i in range(721)]]; cu = [0]
    for a, b in zip(pts, pts[1:]): cu.append(cu[-1]+math.hypot(b[0]-a[0], (b[1]-a[1])*1.6))
    import bisect
    for i in range(n): q = (i*cu[-1]/n+av) % cu[-1]; j = min(719, bisect.bisect(cu, q)-1); P.append((pts[j], i))
    for (X, Y), i in sorted(P, key=lambda e: e[0][1]):
        e = .46*(1+.14*Y/RY); c += g(f'translate({X:.2f} {Y:.2f}) scale({e*(1 if Y < 0 else -1):.3f} {e:.3f})', soldat(av/e+i*17, drapeau=i == 12, lame='#7d8a97')+(g('translate(21 -166)', etoffe(u)) if i == 12 else ''))
    xb = -92; yb = RY*math.sqrt(1-(xb/RX)**2); c += p(f'M{xb-22} {yb+6:.0f}h44l-14 40h-42Z', '#c4b48f', op=.8)+g(f'translate({xb} {yb-1:.1f}) scale(1.02)', assis_face(u))
    return g(f'translate(540 700) scale({z:.3f}) translate(-540 -700)', s+f(c))


DUREES = [(14, 2.6, plan14), (15, 1.9, plan15), (16, 1.4, plan16), (17, 3.1, plan17), (18, 2.3, plan18), (19, 4.2, plan19), (20, .9, plan20), (21, 1.2, plan21), (22, 1.4, plan22), (23, 1.6, plan23), (24, .8, plan24), (25, 3.5, plan25), (26, 2.6, plan26), (27, 2.6, plan27), (28, .8, plan28), (29, 1.4, plan29), (30, 3.1, plan30), (31, 4.0, plan31)]
PLANS2 = []; _t = 26.5
for _n2, _d, _f2 in DUREES: PLANS2.append((round(_t, 3), _d, _f2)); _t += _d
FIN2 = round(_t, 3)
def dessin2(t):
    a, d, f = [x for x in PLANS2 if t >= x[0]-1e-6][-1]; return f(max(0, t-a))


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin2, 'out/celine-lot2', 26.5, FIN2, instants=T or None)
