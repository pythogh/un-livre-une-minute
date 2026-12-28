"""Livre 1 · plans 1 à 12 en affiche, raccords compris (les plans 1, 2, 4 et 5 viennent de pilotes.py).
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/lot1.py [instants…]"""
from pilotes import *
import pilotes as P
from affiche import _f
from corps import pli
OUT = 'out/kafka-lot1'
NUIT, CAR = '#0d2c21', '#43343a'
L_ = lambda pts, c, n=8: p(poly(lissage(pts, n)), c)


# ------------------------------------------------------------ 3 et 12 : le bas de la porte, le rai de lumière
RAI, JOUR = 480, 38                                        # le sol au pied de la porte ; la hauteur du jour sous le battant
def plancher(c1, c2, trait, y1=820):
    q = p(f'M-300 {RAI}H1400V1500H-300Z', c2)+p(f'M-300 {RAI}H1400V{y1:.0f}Q540 {y1+90:.0f} -300 {y1:.0f}Z', c1)
    for i in range(-9, 10): q += tr(f'M{540+i*88} {RAI}L{540+i*88*2.6:.0f} 1500', trait, 6)
    return q


def bas_de_porte(op):
    q = p(f'M-300 -900H1400V{RAI}H-300Z', NUIT)
    for i in range(-3, 12): q += tr(f'M{-26+i*126} -900V{RAI-JOUR-4}', '#081d16', 6)
    q += tr(f'M-300 {RAI-190}H1400M-300 {RAI-116}H1400', '#081d16', 9)+tr(f'M-300 {RAI-177}H1400', '#1c5a43', 4)
    return q+(p(f'M-300 -900H1400V{RAI-JOUR}H-300Z', INK, op=op) if op > 0 else '')


EY = 520                                                    # l'œil à l'écran
def cam3(t):
    """La caméra : tout contre la serrure, puis elle recule jusqu'au costume accroché à la même porte."""
    k = douce(5.66, 6.52, t); z4 = 1.02+.05*rampe(6.3, 9.2, t); z = zoom(10.25*(1-.05*_f(4.9, 5.8, t)), z4, k)
    a = (z4/z-.0995)/(1-.0995) if k < 1 else 1; a = max(0, min(1, a)); cx = mix(LX, 540, a); cy = mix(LY+(640-EY)/z, 640, a)
    return f'translate(540 640) scale({z:.4f}) translate({-cx:.3f} {-cy:.3f})'


def regard(t):
    clin = 1-S(math.pi*_f(5.36, 5.54, t)); return mix(.55, 1, sort(4.98, 5.16, t))*max(.03, clin), 34*rampe(5.0, 5.14, t)-78*rampe(5.18, 5.30, t)+44*rampe(5.46, 5.60, t), 4


def plan3(t):
    """« Et ce n'est même pas le pire. » : quelqu'un nous regarde par la serrure."""
    s = plan45(t, regard(t), cam3(t)); n = rampe(4.94, 5.24, t)
    return s+(p(f'M-10 {mix(-10, -800, n):.0f}H1100V{mix(1400, -30, n):.0f}L-10 {mix(2000, -20, n):.0f}Z', INK) if n < 1 else '')+(blanc(t) if n < .55 else '')


def blanc(t):
    """Le rabat du drap devient le blanc de l'œil : le même papier, au même endroit."""
    m = rampe(4.50, 4.92, t); z = 1.10-.13*douce(0, 3.0, t)-.02*rampe(2.6, 4.86, t); a = math.radians(-7); haut, bas = P.rabat(t, 1)
    f = lambda q: (540+z*((q[0]-540)*C(a)-(q[1]-690)*S(a)), 690+z*((q[0]-540)*S(a)+(q[1]-690)*C(a)))
    o, rx, ry = regard(t); h, b = P.almande(24, o); M = lambda A, B: [(mix(f(u)[0], 540+1.25*v[0], m), mix(f(u)[1], EY+1.25*v[1], m)) for u, v in zip(A, B)]
    H_, B_ = M(haut, h), M(bas, b); q = p(poly(H_+B_[::-1]), '#fdf5e2'); i = sort(4.80, 4.96, t)
    if i > 0: q += clip(poly(H_+B_[::-1]), el(540+1.25*rx, EY+5, 103*i, 103*i, OR)+el(540+1.25*rx, EY+5, 53*i, 53*i, INK)+el(572+1.25*rx, EY-30, 19*i, 19*i, '#ffffff'))
    return q


def lit3(t):
    """2 → 3 : l'ombre couvre le lit, sauf le rabat du drap."""
    if t < 4.42: return lit(t)
    n = rampe(4.42, 4.72, t); s = lit(t) if n < 1 else fond(INK)
    if n < 1: s += p(f'M-10 -10H1100V{mix(-150, 1500, n):.0f}L-10 {mix(600, 2200, n):.0f}Z', INK)
    return s+blanc(t)


def plan34(t): return plan45(t, regard(t), cam3(t))


# ------------------------------------------------------------ 6 : la valise
def pere_assis(c=INK):
    q = L_([(-60, 0, 1), (-66, -120), (-58, -190), (-28, -222), (-20, -240, 1), (-44, -262), (-46, -304), (-14, -330), (22, -318), (32, -286, 1), (46, -268, 1), (34, -262, 1), (48, -248, 1), (30, -238), (22, -222), (8, -212, 1), (40, -190), (58, -140), (104, -128), (112, -112), (60, -104), (40, -90), (70, -80), (120, -76), (126, -50), (120, 0, 1), (96, 0, 1), (92, -44), (40, -40), (30, 0, 1)], c)
    return q
def mere_assise(c=INK):
    return L_([(70, 0, 1), (64, -110), (50, -170), (24, -196), (18, -214, 1), (40, -222), (62, -240), (54, -268), (32, -272), (14, -294), (-16, -286), (-26, -258, 1), (-36, -238, 1), (-24, -230), (-20, -212), (-4, -204, 1), (-24, -180), (-44, -130), (-92, -120), (-96, -106), (-46, -98), (-40, -84), (-100, -70), (-112, 0, 1)], c)
def grete_assise(c=INK, ruban=OR):
    q = L_([(-58, 0, 1), (-56, -120), (-40, -172), (-14, -190), (-12, -206), (-36, -224), (-38, -264), (0, -290), (38, -264), (36, -224), (12, -206), (14, -190), (40, -172), (56, -120), (58, 0, 1)], c)
    return q+noeud(0, -288, .52, ruban)
def noeud(x, y, k=1, c=OR, b=0):
    """Le ruban de Grete."""
    return g(f'translate({x:.1f} {y:.1f}) scale({k}) rotate({b:.1f})', L_([(0, 0, 1), (-34, -34), (-84, -40), (-92, 0), (-78, 34), (-30, 26)], c)+L_([(0, 0, 1), (34, -34), (84, -40), (92, 0), (78, 34), (30, 26)], c)+tr('M-22 0L-66 -8M22 0L66 -8', ORF, 6)+p('M-16 -18H16V18H-16Z', ORF))


def lampe(x, y, l, a=0):
    """La lampe du salon et de la chambre : un globe orange au bout d'un fil."""
    return g(f'rotate({a:.2f} {x} {y})', tr(f'M{x} {y}V{y+l}', INK, 7)+p(f'M{x-20} {y+l}H{x+20}L{x+26} {y+l+18}H{x-26}Z', INK)+el(x, y+l+58, 48, 46, OR)+tr(f'M{x-26} {y+l+46}Q{x-22} {y+l+30} {x-8} {y+l+26}', PAP, 6))


OUVRE = (11.94, 13.08)                                       # « … toute sa famille » : le couvercle bascule vers nous sur ses charnières
def angle_couvercle(t):
    """0 : fermé. 180 : il pend sous la valise. Il part doucement, tombe, rebondit, puis suit les secousses de « panique »."""
    v = _f(*OUVRE, t); a = 180*mix(v*v*(3-2*v), v*v, .45); u = t-OUVRE[1]
    if u > 0: a -= 17*abs(S(7.2*u))*math.exp(-3.4*u)
    return a-P.paniq(t)*7*(.5+.5*S(5.6*(t-13.6)))


def couvercle(t):
    """Un vrai couvercle, dans l'espace : dessus de cuir, tranche, doublure rayée. h : hauteur depuis la charnière ; q : profondeur derrière le dessus."""
    a = math.radians(angle_couvercle(t)); T = 52; F_ = 3300; ey = 700
    def pj(x, h, q=0):
        y, z = 1088-(h*C(a)+q*S(a)), h*S(a)-q*C(a)+(0 if a else 0); k = F_/(F_-z); return 540+(x-540)*k, ey+(y-ey)*k
    def cadre(m, r, q=0):                                    # un rectangle arrondi, en retrait de m
        x0, x1, h0, h1 = 124+m, 956-m, m, 656-m; o = []
        for cx, cy, d in ((x1-r, h1-r, 0), (x0+r, h1-r, 90), (x0+r, h0+r, 180), (x1-r, h0+r, 270)): o += [pj(cx+r*C(math.radians(d+e)), cy+r*S(math.radians(d+e)), q) for e in range(0, 91, 15)]
        return o
    aire = lambda P_: sum(m[0]*n[1]-n[0]*m[1] for m, n in zip(P_, P_[1:]+P_[:1]))
    rect = lambda x0, x1, h0, h1, q=0: poly([pj(x0, h0, q), pj(x1, h0, q), pj(x1, h1, q), pj(x0, h1, q)])
    dessus, fond_ = cadre(0, 42), cadre(0, 42, T); dehors = aire(dessus) < 0 if a else True; s = ''
    if a > 1.6:                                              # son ombre sur l'herbe, une fois qu'il pend
        o = rampe(1.6, 2.6, a); s += clip('M-900 1106H2000V2600H-900Z', g('translate(26 30)', p(poly(dessus), '#063d29', op=round(.75*o, 3))))
    if a:                                                    # la tranche : tout ce qui relie le dessus au dessous
        from shapely.geometry import MultiPoint
        H = list(MultiPoint(dessus+fond_).convex_hull.exterior.coords); s += p(poly(H), ORF)+tr(poly(H), INK, 12)
    if dehors:
        q = p(poly(dessus), OR)+clip(poly(dessus), p(poly([pj(100, 690), pj(980, 690), pj(980, 568), pj(100, 188)]), '#ff9a63', op=.38)+p(rect(100, 980, -12, 78), ORF, op=.5))+tr(poly(cadre(22, 26)), ORF, 6)
        for x in (278, 758): q += p(rect(x, x+44, 0, 656), ORF)+fil([pj(x, 656), pj(x, 0)], INK, 6)+fil([pj(x+44, 656), pj(x+44, 0)], INK, 6)+p(rect(x-8, x+52, 408, 478), INK)+p(rect(x+8, x+36, 422, 464), PAP)
        R_ = lambda u, v: pj(540+u*C(.122)+v*S(.122), 288+u*S(.122)-v*C(.122)); e = lambda x0, y0, x1, y1: poly([R_(x0, y0), R_(x1, y0), R_(x1, y1), R_(x0, y1)])
        q += p(e(-120, -70, 120, 70), INK)+p(e(-111, -61, 111, 61), PAP)+p(e(-111, -61, 111, -26), VT)+fil([R_(-84, 4), R_(84, 4)], INK, 8)+fil([R_(-84, 32), R_(40, 32)], INK, 8)
        s += q+(p(poly(dessus), INK, op=round(.42*S(min(a, math.pi/2)), 3)) if a else '')+tr(poly(dessus), INK, 12)
    else:
        trou, creux = cadre(30, 24, T), cadre(30, 24, 8)     # la doublure est au fond du couvercle : on en voit les bords intérieurs
        s += p(poly(fond_), OR)+tr(poly(cadre(14, 32, T)), ORF, 5)+p(poly(trou), '#7a2d12')
        d = p(poly(creux), '#e6d0a4')+''.join(p(rect(x, x+26, 0, 656, 8), '#d9bd86') for x in range(150, 960, 58))
        d += p(rect(250, 372, 78, 300, 8), '#fdf5e2')+fil([pj(268, 104, 8), pj(354, 104, 8)], INK, 5)+tr(rect(250, 372, 78, 300, 8), INK, 5)+p(rect(640, 806, 96, 300, 8), VT)+tr(rect(640, 806, 96, 300, 8), INK, 5)+p(rect(664, 690, 96, 300, 8), PAP)
        d += p(rect(100, 980, 136, 660, 8), '#c9a36c')+''.join(p(rect(x, x+26, 136, 660, 8), '#bb925a') for x in range(150, 960, 58))+fil([pj(100, 136, 8), pj(980, 136, 8)], INK, 7)+fil([pj(100, 152, 8), pj(980, 152, 8)], '#fdf5e2', 5)      # la poche : une lettre, un billet
        s += clip(poly(trou), clip(poly(creux), d)+tr(poly(creux), INK, 4)+p(poly(trou), INK, op=round(.50*(1-rampe(1.7, 3.0, a))+.10, 3)))+tr(poly(trou), INK, 6)+tr(poly(fond_), INK, 10)
    return s


def valise(t, b=0):
    """« Gregor fait vivre toute sa famille. » : ils dînent dans la valise qu'il porte. b : son inclinaison ; la lampe et les assiettes la contrarient."""
    q = g('translate(26 34)', p('M112 470Q112 420 162 420H918Q968 420 968 470V1050Q968 1100 918 1100H162Q112 1100 112 1050Z', '#063d29'), .75)
    q += tr('M392 432V372Q392 322 442 322H638Q688 322 688 372V432', INK, 50)+tr('M392 432V372Q392 322 442 322H638Q688 322 688 372V432', ORF, 32)
    q += p('M112 470Q112 420 162 420H918Q968 420 968 470V1050Q968 1100 918 1100H162Q112 1100 112 1050Z', INK)+p('M124 474Q124 432 166 432H914Q956 432 956 474V1046Q956 1088 914 1088H166Q124 1088 124 1046Z', OR)
    q += tr('M146 480Q146 454 172 454H908Q934 454 934 480V1040Q934 1066 908 1066H172Q146 1066 146 1040Z', ORF, 6)
    if t > OUVRE[0]:                                         # le salon
        d = p('M186 494H894V1026H186Z', PAP)
        for j, y in enumerate(range(530, 960, 92)):
            for x in range(200+(46 if j % 2 else 0), 920, 92): d += motif(x, y, SAB, .62)
        d += p('M186 494H894V560L186 850Z', '#c9a36c', op=.42)+p('M186 954H894V1026H186Z', ORF)+tr('M186 954H894', INK, 7)
        gl = -b*7
        d += lampe(540, 494, 14, -b*1.5)
        d += g(f'translate({540+gl*.25:.1f} 966) rotate({-b*.30:.2f}) scale(.88)', grete_assise())
        d += g(f'translate({318+gl*.3:.1f} 1012) rotate({-b*.35:.2f}) scale(1.16)', pere_assis())+g(f'translate({770+gl*.3:.1f} 1012) rotate({-b*.35:.2f}) scale(1.12)', mere_assise())
        d += p('M392 872H690V892H392Z', INK)+p('M404 890H678L664 954H418Z', '#fdf5e2')+tr('M470 892L474 950M540 892V950M610 892L606 950', SAB, 6)
        for x, w in ((452, 34), (540, 30), (628, 34)): d += p(f'M{x-w+gl:.1f} 858H{x+w+gl:.1f}Q{x+w*.6+gl:.1f} 874 {x+gl:.1f} 874Q{x-w*.6+gl:.1f} 874 {x-w+gl:.1f} 858Z', OR)+tr(f'M{x+gl:.1f} 846Q{x+gl+9*S(3*t+x):.1f} 828 {x+gl-4:.1f} 812', SAB, 5)
        q += clip('M186 494H894V1026H186Z', d)+tr('M186 494H894V1026H186Z', INK, 12)
    for x, y in ((112, 420), (968, 420), (112, 1100), (968, 1100)): q += p(f'M{x} {y}h{96 if x<500 else -96}l{-96 if x<500 else 96} {96 if y<700 else -96}Z', ORF)
    q += couvercle(t)
    for x in (300, 780): q += p(f'M{x-24} 416H{x+24}V494H{x-24}ZM{x-24} 1026H{x+24}V1104H{x-24}Z', INK)+p(f'M{x-15} 440H{x+15}V470H{x-15}Z', PAP)
    return q


# ------------------------------------------------------------ 7 : le chef
def haut_de_forme():
    q = L_([(-250, -6), (-190, 10, 1), (-164, -10, 1), (-176, -300), (-182, -338, 1), (0, -352), (182, -338, 1), (176, -300), (164, -10, 1), (190, 10, 1), (250, -6), (214, 44), (0, 66), (-214, 44)], INK)
    return q+p('M-166 -78Q0 -56 166 -78L165 -8Q0 18 -165 -8Z', '#3f3034')
def membre(P_, L, c=INK):
    """Un membre : une suite d'articulations et leur demi-largeur, d'un seul tenant."""
    q = ''
    for (a, b), (u, v) in zip(zip(P_, P_[1:]), zip(L, L[1:])):
        d = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; nx, ny = -(b[1]-a[1])/d, (b[0]-a[0])/d
        q += p(poly([(a[0]+nx*u, a[1]+ny*u), (b[0]+nx*v, b[1]+ny*v), (b[0]-nx*v, b[1]-ny*v), (a[0]-nx*u, a[1]-ny*u)]), c)
    return q+''.join(el(x, y, l, l, c) for (x, y), l in zip(P_, L))


def soulier(x, y, sg, a=0):
    """sg : 1 = pointe à droite. (x, y) : le talon au sol."""
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({sg} 1)', L_([(-34, 0, 1), (-36, -34), (-28, -66, 1), (34, -66, 1), (48, -40), (96, -28), (112, -10), (110, 0, 1)], INK)+tr('M56 -24Q84 -20 94 -10', '#8a6a55', 5))


def chef(pas=0, bal=0):
    """Le chef, de profil, en entier. Origine : le sol entre ses pieds. pas : 0 → 1, il avance d'un pas."""
    dx = 62*pas; lv = 46*S(math.pi*pas); av = -20+150*pas                       # pied avant ; le pied arrière ne bouge pas
    q = membre([(-34+dx, -260), (-60+dx*.4, -140), (-96, -40)], (48, 40, 32))+soulier(-96, 0, 1, 10*pas)
    q += membre([(34+dx, -260), (mix(18, 92, pas), -142-lv*.5), (av, -40-lv)], (50, 42, 33))+soulier(av, -lv, 1, -14*S(math.pi*pas))
    h = L_([(-40, -812, 1), (-104, -768), (-140, -640), (-134, -430), (-162, -205, 1), (-20, -190), (140, -205, 1), (146, -400), (178, -530), (150, -668), (84, -772), (42, -812, 1)], INK)
    h += tr('M-120 -724Q-138 -620 -130 -440L-152 -230', '#ffb184', 7)+tr('M96 -700Q140 -560 112 -230', CAR, 7)+''.join(el(134-3*i, -560+78*i, 9, 9, OR) for i in range(4))
    # la tête : nez, moustache relevée, barbiche ; le col blanc
    h += L_([(-58, -820, 1), (-72, -880), (-66, -950, 1), (62, -950, 1), (66, -912), (94, -886), (90, -874, 1), (70, -872), (96, -856), (72, -846), (84, -806), (64, -784, 1), (36, -802), (20, -780, 1), (-40, -780, 1)], INK)+p('M-48 -806L52 -790L44 -768L-56 -782Z', '#fdf5e2')
    h += g('translate(0 -942) rotate(3) scale(.46 .56)', haut_de_forme()+tr('M-152 -300L-142 -90', '#ffb184', 15))
    main = (232, -508-26*S(math.pi*pas)); co = pli((26, -700), main, 172, 176, 1)
    h += membre([(26, -700), co, main], (52, 42, 26))+tr(f'M{co[0]-30:.0f} {co[1]-14:.0f}Q{co[0]:.0f} {co[1]+30:.0f} {main[0]-34:.0f} {main[1]+32:.0f}', CAR, 6)
    h += canne(main[0]+6, main[1]-26, main[0]+34, -4-26*S(math.pi*pas), .9)+p(f'M{main[0]-34:.0f} {main[1]-26:.0f}l22 -8l12 52l-22 6Z', '#fdf5e2')+el(main[0]+4, main[1], 30, 27, INK)
    return q+g(f'translate({dx:.1f} {-6*S(math.pi*pas):.1f}) rotate({bal:.2f} 0 -220)', h)


def canne(x0, y0, x1, y1, k=1, bout=True):
    """La canne du chef, la même jusqu'au plan 12 : noire, pommeau clair. (x0, y0) : le pommeau."""
    a = math.degrees(math.atan2(y1-y0, x1-x0)); l = math.hypot(x1-x0, y1-y0)/k
    return g(f'translate({x0:.1f} {y0:.1f}) rotate({a:.2f}) scale({k})', p(f'M0 -15H{l-34:.0f}V13H0Z', INK)+(p(f'M{l-40:.0f} -12H{l:.0f}V11H{l-40:.0f}Z', PAP) if bout else '')+p('M36 -19H46V18H36ZM52 -19H58V18H52Z', PAP)+el(0, 0, 36, 34, INK)+el(0, 0, 29, 27, PAP)+tr('M-14 -9Q-8 -18 4 -18', '#ffffff', 5)+tr(f'M70 -7H{l-60:.0f}', '#6a555a', 4))


def palier(t):
    s = mur(OR, '#e2571f', -150, 1300, -150, 1200)+p('M-10 -10H1100V80L-10 760Z', ORF, op=.80)
    s += p('M-10 1180H1100V1400H-10Z', '#7a2d12')+tr('M-10 1180H1100', INK, 9)
    for i in range(-8, 14): s += tr(f'M{300+i*110} 1184L{300+(i)*200} 1400', INK, 5)
    return s+porte_salon(690, 1180, 1.10)


def porte_salon(x, sol, k=1, cle_=None):
    """La porte de Gregor vue du salon ou du palier : 430 × 915, serrure à gauche, gonds à droite. k = 1 : échelle du père (0,84)."""
    q = p('M-30 0V-945H460V0Z', INK)+p('M-18 0V-933H448V0Z', '#fdf5e2')+p('M0 0V-915H430V0Z', INK)+p('M6 0V-909H424V0Z', VT)+p('M6 0V-909H424V-886H26V0Z', '#075c3c')   # l'ombre de l'embrasure : le battant est en retrait
    for i in range(1, 6): q += tr(f'M{6+i*70} -909V0', VF, 5)
    for y in (-790, -170): q += tr(f'M6 {y}H424M6 {y+36}H424', INK, 6)
    q += ''.join(p(f'M408 {y}H434V{y+84}H408Z', INK)+tr(f'M421 {y+8}V{y+76}', OR, 5) for y in (-850, -118))   # les gonds
    q += g('translate(46 -440) scale(.088)', p('M-318 -480H318V650H-318Z', INK)+p('M-280 -442H280V612H-280Z', OR)+p('M-86 190A205 205 0 1 1 86 190L150 500H-150Z', INK))
    return g(f'translate({x} {sol}) scale({k})', q+(cle_ or ''))


def plan7(t):
    """6 → 7 : l'ombre d'un haut-de-forme monte sur la valise et l'avale ; cette ombre est le chef, trop grand pour la porte."""
    m = _f(14.86, 15.52, t)**1.35; k = zoom(5.0, 1, sort(15.52, 16.0, t)); u = (k-1)/4.0
    x = mix(350, 530, u); y = 1180+(2701-1180)*u if t >= 15.52 else mix(6690, 2701, m)
    s = plan45(t) if t < 15.52 else palier(t); pas = rampe(16.02, 16.34, t); choc = amorti(t-16.34, 9, 13, 48)
    if t > 15.52: s += clip('M-10 1180H1100V1400H-10Z', g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', p(f'M-170 6L{230+62*pas:.0f} 6L-160 420H-900Z', INK, op=.55)))
    s += g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', g('scale(.93)', chef(pas, 1.5*pas+1.1*S(2.6*(t-16.3))*(t > 16.34))))
    z = 1+.03*_f(16.0, 16.46, min(t, 16.46)); s = g(f'translate(540 {640+choc:.1f}) scale({z:.4f}) translate(-540 -640)', s)
    return s if t < 16.46 else trou_de_serrure(t, s, 540+z*(TX7-540), 640+z*(TY7-640), z)


TX7, TY7, TK7 = 690+1.10*46, 1180-1.10*440, 1.10*.088        # le trou de la serrure, sur le palier
FIN7 = 17.02
def trou_de_serrure(t, s, fx, fy, z):
    """7 → 8 : la caméra passe par le trou de la serrure. Dedans, la chambre et la clé grandissent avec lui."""
    f = _f(16.46, FIN7, t); f = f*f*(3-2*f); k = zoom(1, 60, f); h = rampe(0, .55, f); ex, ey = mix(fx, 540, h), mix(fy, 640, h); K = k*z*TK7
    trou = 'M-86 190A205 205 0 1 1 86 190L150 500H-150Z'; n = 1-rampe(.25, .75, f); e8 = zoom(.42, 1, f)
    dedans = g(f'translate({ex:.2f} {ey:.2f}) scale({e8:.4f}) translate(-540 -640)', plan8(t)+(p('M-900 -900H2000V2300H-900Z', INK, op=round(n, 3)) if n > 0 else ''))
    return g(f'translate({ex:.2f} {ey:.2f}) scale({k:.4f}) translate({-fx:.2f} {-fy:.2f})', s)+g(f'translate({ex:.2f} {ey:.2f}) scale({K:.5f})', clip(trou, g(f'scale({1/K:.5f}) translate({-ex:.2f} {-ey:.2f})', dedans)))


# ------------------------------------------------------------ 8 : la clé
def cle():
    """La clé de la chambre (8 et 21), de profil. Origine : le centre de l'anneau."""
    A = [(-150, 0), (-128, -84), (-60, -122), (20, -104), (66, -52), (96, -26, 1), (96, 26, 1), (66, 52), (20, 104), (-60, 122), (-128, 84)]; B = [(-104, 0), (-88, -54), (-46, -78), (6, -64), (34, -24), (40, 0), (34, 24), (6, 64), (-46, 78), (-88, 54)]
    a, b = poly(lissage(A, 8)), poly(lissage(B, 8)[::-1])
    return a, b


def anneau(sy):
    a, b = cle(); ep = 26*math.sqrt(max(0, 1-sy*sy)); q = ''                       # l'épaisseur apparaît quand l'anneau se présente de champ
    for d in np.linspace(-ep, ep, 7): q += g(f'translate(0 {d:.1f}) scale(1 {max(.03, abs(sy)):.3f})', f'<path d="{a}{b}" fill="{ORF}" stroke="{INK}" stroke-width="12" fill-rule="evenodd"/>')
    q += g(f'translate(0 {-ep:.1f}) scale(1 {max(.03, abs(sy)):.3f})', f'<path d="{a}{b}" fill="{OR}" fill-rule="evenodd"/>'+tr('M-128 -16Q-118 -70 -60 -98', '#ffb184', 9))
    return q


def croc(sg):
    """Une mandibule : un grand croissant noir, une dent, quelques poils raides."""
    P_ = [(-460, 60, 1), (-430, -150), (-300, -300), (-110, -330), (60, -260), (150, -140), (168, -30, 1), (120, -96), (60, -140), (20, -150, 1), (6, -84, 1), (-34, -158, 1), (-130, -176), (-230, -110), (-270, 40, 1)]
    q = ''.join(tr(f'M{x} {y}l{dx} {dy}', INK, 7) for x, y, dx, dy in ((-352, -246, -30, -34), (-292, -296, -22, -42), (-222, -318, -12, -44), (-150, -324, -2, -46), (-76, -318, 10, -42), (-6, -290, 20, -36)))
    q += L_(P_, INK)+tr('M-404 -130Q-300 -270 -120 -298Q10 -284 90 -200', '#5a464b', 8)+tr('M-300 -96Q-230 -190 -130 -206', '#43343a', 6)+tr('M108 -150Q136 -112 146 -78', '#8a6a55', 6)
    return g(f'scale(1 {sg})', q)


def porte8(x, w, v=0):
    """La porte vue de côté, puis de face quand elle pivote. x : la face où est la serrure ; w : largeur visible ; v : elle s'ouvre et montre sa tranche."""
    q = p(f'M{x} -50H{x+w:.0f}V1900H{x}Z', VF)
    for i in range(1, 5): q += tr(f'M{x+w*i/5:.0f} -50V1900', NUIT, 7)
    q += clip(f'M{x+34} -50H{x+w:.0f}V1900H{x+34}Z', g(f'translate({x} 0)', veines(40, 560, 0, 1300, 26, 8, '#0a4a32', 1)))
    for y in (210, 1080): q += p(f'M{x} {y}H{x+w:.0f}V{y+62}H{x}Z', '#0a4a32')+tr(f'M{x} {y}H{x+w:.0f}M{x} {y+62}H{x+w:.0f}', NUIT, 10)+''.join(el(x+w*(i+.5)/5, y+31, 9, 9, NUIT)+el(x+w*(i+.5)/5-2, y+28, 4, 4, '#2f8f5b') for i in range(5))
    q += p(f'M{x} -50H{x+34}V1900H{x}Z', '#2f9c68')+tr(f'M{x+34} -50V1900', INK, 7)+tr(f'M{x+22} -50V1900', VF, 4)
    e = 92*min(1, v*2.2)                                     # sa tranche, face à nous dès qu'elle s'ouvre
    if e > 1: X = x+w; q += p(f'M{X:.0f} -50h{e:.0f}V1900h{-e:.0f}Z', teinte(VT, PAP, .42))+p(f'M{X+e*.68:.0f} -50h{e*.32:.0f}V1900h{-e*.32:.0f}Z', teinte(VT, PAP, .12))+p(f'M{X+e*.2:.0f} 520h{e*.6:.0f}v240h{-e*.6:.0f}Z', OR)+tr(f'M{X+e*.2:.0f} 520h{e*.6:.0f}v240h{-e*.6:.0f}Z', INK, 6)+tr(f'M{X:.0f} -50V1900', INK, 8)
    return q+p(f'M{x-22} 430H{x+22}V850H{x-22}Z', INK)+p(f'M{x-14} 440H{x+14}V840H{x-14}Z', OR)+tr(f'M{x-6} 500V600M{x-6} 680V780', '#ffb184', 5)+el(x, 474, 6, 6, INK)+el(x, 806, 6, 6, INK)


@lru_cache(None)
def fond8():
    """Le mur de sa chambre, de tout près : le même papier peint qu'aux plans 13, 14 et 18, le jour en biais."""
    m = lambda c: ''.join(motif(x+(105 if j % 2 else 0), y, c, 1.35) for j, y in enumerate(range(60, 1900, 190)) for x in range(-40, 1100, 210))
    ombre_ = 'M-10 -10H1100V160L-10 760Z'
    return p('M-10 -10H1100V1900H-10Z', VT)+m('#078a4c')+p(ombre_, VF)+clip(ombre_, m('#0a4a32'))


def plan8(t):
    v = _f(18.66, 19.22, t)**1.5; xp = mix(770, -760, v); w = mix(420, 560, v); dx = xp-770
    s = escalier(t) if v > 0 else ''
    fnd = p(f'M-10 -10H{xp+60:.0f}V1900H-10Z', VT)+clip(f'M-10 -10H{xp+60:.0f}V1900H-10Z', fond8()+g(f'translate({34+dx:.0f} 62)', p('M470 622H780V658H470ZM520 604H552V676H520ZM700 604H730V676H700Z', NUIT)+g('translate(400 640)', p(rond(0, 0, 1)+cle()[0], 'none')+f'<path d="{cle()[0]}{cle()[1]}" fill="{NUIT}" fill-rule="evenodd" transform="scale(1 {max(.06, abs(C(math.pi*douce(17.62, 18.34, t)))):.3f})"/>'), .30))
    s += fnd
    serre = sort(16.86, 17.42, t); tour = douce(17.62, 18.34, t); sy = C(math.pi*tour); lache = sort(18.46, 18.9, t)
    ouv = 15*(1-serre)+15*lache+1.0*S(16*t)*(serre >= 1)*(1-lache)
    s += p(f'M{470+dx:.0f} 616H{780+dx:.0f}V664H{470+dx:.0f}Z', INK)+p(f'M{470+dx:.0f} 625H{780+dx:.0f}V655H{470+dx:.0f}Z', OR)+tr(f'M{500+dx:.0f} 633H{750+dx:.0f}', '#ffb184', 6)
    for x in (520, 700): s += p(f'M{x+dx:.0f} 600H{x+30+dx:.0f}V680H{x+dx:.0f}Z', INK)+p(f'M{x+7+dx:.0f} 607H{x+23+dx:.0f}V673H{x+7+dx:.0f}Z', OR)
    s += g(f'translate({400+dx:.1f} 640)', anneau(sy))
    e = max(.20, abs(sy)); x0 = 300-330*(1-serre)-520*lache+dx*.8
    for sg in (-1, 1): s += g(f'translate({x0:.1f} {640+3*S(23*t)*(0 < tour < 1):.1f}) scale(1 {e:.3f}) rotate({-sg*ouv*-1:.2f} -460 0)', g('translate(0 0)', croc(-sg)))
    s += porte8(xp, w, v)
    if v > 0: X_ = xp+w+92*min(1, v*2.2); s += p(f'M{X_:.0f} -50h10V1900h-10Z', INK)
    z = 1+.04*_f(16.86, 18.66, t); return s if v > 0 else g(f'translate(540 640) scale({z:.4f}) translate(-540 -640)', s)


# ------------------------------------------------------------ 9 et 10 : la cage d'escalier devient la jupe
CX9, CY9 = 400, 446; PAS = 28; TOURS = 6
CANNE = (1010, 800, 640, 1296)
def dalle():                                               # le palier du haut, où la canne est restée
    q = p('M1100 520V1400H300Z', '#8f3515')+tr('M1100 520L300 1400', INK, 16)+tr('M1100 548L326 1400', '#ffb184', 5)
    for i in range(1, 6): q += tr(f'M{1100} {520+i*190}L{300+i*172} 1400', '#5c200c', 6)
    return q


def spirale(t, m, enf=0):
    """m : 0 = escalier en colimaçon, 1 = jupe à volants vue d'en haut. Mêmes marches, mêmes plis."""
    b = -math.log(.60)/(2*math.pi); gon = 1+.09*S(math.pi*_f(20.44, 20.80, t))-.05*rampe(20.75, 21.2, t)
    J = (452, 330, 226, 140, 74, 40, 20)
    def rho(n, i, bas=False):
        th = 2*math.pi*(n+i/PAS)+enf; r = 1010*math.exp(-b*(2*math.pi*(n+i/PAS)))
        k = J[min(n, 6)]*gon*(1+(.026*S(7*2*math.pi*i/PAS+n)+.018*S(3*2*math.pi*i/PAS+2*n)) if n < 2 else 1)
        return th, mix(r, k, m)
    pt = lambda n, i: (lambda v: (CX9+v[1]*C(v[0]), CY9+v[1]*S(v[0])))(rho(n, i)); q = ''; SS = 4
    for n in range(TOURS):
        f = .60**(n*.55); c1, c2 = teinte(OR, INK, 1-f), teinte(ORF, INK, 1-f); ligne = [pt(n, i/SS) for i in range(PAS*SS+1)]
        for i in range(PAS): q += p(poly([(CX9, CY9)]+ligne[i*SS:(i+1)*SS+1]), teinte((c1, c2)[i % 2], ('#4a383e', '#2a2023')[i % 2], m))
        larg = 26*.62**n; q += fil(ligne, INK, max(3, larg*(1-m)+13*m*(n < 4)))
        if n < 4: q += fil(ligne, teinte('#ffb184', PAP, m), max(2, larg*.28*(1-m)+6*m))
    return q


def hat_dessus(x, y, r, inc, a, m=0):
    """Le haut-de-forme vu d'en haut, qui tourne ; m → le chignon."""
    dx, dy = inc*r*.9*C(a), inc*r*.9*S(a); q = el(0, 0, r, r*(1-.25*inc), INK)
    n = 9; q += ''.join(el(dx*i/n, dy*i/n, r*.62, r*.62*(1-.25*inc), INK if i not in (2, 3) else teinte(OR, INK, m)) for i in range(n+1))
    q += el(dx, dy, r*.56, r*.56*(1-.25*inc), teinte('#4a383e', INK, m))+f'<ellipse cx="0" cy="0" rx="{r*.95:.1f}" ry="{r*.95*(1-.25*inc):.1f}" fill="none" stroke="{teinte("#ffb184", INK, m)}" stroke-width="{max(2, r*.035):.1f}"/>'
    if m > 0: q += g('', ''.join(tr(f'M{r*u*C(v):.1f} {r*u*S(v):.1f}Q{r*u*1.2*C(v+.8):.1f} {r*u*1.2*S(v+.8):.1f} {r*u*C(v+1.7):.1f} {r*u*S(v+1.7):.1f}', '#8a6a55', 5) for u, v in ((.75, .3), (.72, 2.5), (.7, 4.5), (.35, 1), (.33, 4))), m)
    return g(f'translate({x:.1f} {y:.1f})', q)


def escalier(t):
    """Le chapeau tombe dans la cage d'escalier ; on tombe avec lui, et le salon s'ouvre au fond."""
    p_ = _f(20.02, 20.40, t)**1.8; z = zoom(1, 26, p_); u = _f(19.0, 20.10, t); r = zoom(330, 60, u**.9); inc = .55*(1-u)*(.6+.4*S(9*t))
    q = fond('#8f3515')+spirale(t, 0, .10*(t-19.3))
    s = g(f'translate({CX9} {CY9}) scale({z:.4f}) translate({-CX9} {-CY9})', q) if p_ > 0 else q
    if p_ > 0: s += clip(rond(CX9, CY9, 54*z), salon(t))
    d = dalle()+canne(*CANNE); s += g(f'translate({900*p_:.0f} {900*p_:.0f})', d)
    if 54*z > 88: return s                                  # le chapeau est devenu sa tête
    return s+hat_dessus(CX9+150*(1-u)**1.5*C(5*u+1), CY9+120*(1-u)**1.5*S(5*u+1), r, abs(inc), 9*u, rampe(20.0, 20.3, t))


# ------------------------------------------------------------ 10 et 11 : le salon, une seule pièce, une seule caméra
SOLS = 1092
def mere(t):
    """La mère, de profil. Ses pieds restent au sol ; le corps bascule en arrière, le haut un peu en retard."""
    N = 60; L = 586; X, Y = [400.], [float(SOLS)]; th = []
    for i in range(N+1):
        a = i/N; d = _f(20.44+.05*a, 20.94+.06*a, t); f = d**2.1; reb = amorti(t-20.98-.03*a, 3.2, 9, 24)
        th.append(math.radians(mix(-90+6*S(2.2*a)*rampe(20.36, 20.5, t), -4-7*S(math.pi*a), f)-reb*a+16*S(math.pi*a)*S(math.pi*f)))
    for a in th[1:]: X.append(X[-1]+L/N*C(a)); Y.append(Y[-1]+L/N*S(a))
    T = np.interp(np.linspace(0, 1, N+1), [0, .06, .30, .50, .60, .70, .80, .90, .955, 1], [138, 130, 92, 57, 41, 50, 59, 46, 20, 20]); tomb = _f(20.44, 20.95, t)
    av = [(x+S(a)*w*.92, min(SOLS, y-C(a)*w*.92)) for x, y, a, w in zip(X, Y, th, T)]; ar = [(x-S(a)*w, min(SOLS, y+C(a)*w)) for x, y, a, w in zip(X, Y, th, T)]
    q = ''.join(el(x, SOLS-36, 15, 34, INK) for x in (X[0]-22, X[0]-2)) if tomb > .8 else ''   # ses bottines
    q += p(poly(av+ar[::-1]), INK)
    for f_ in (-.45, .05, .5): q += fil([(x+S(a)*w*f_, min(SOLS-4, y-C(a)*w*f_)) for x, y, a, w in list(zip(X, Y, th, T))[3:32]], CAR, 6)
    i = 45; ep = (X[52], Y[52]); a = math.degrees(th[-1])+90; hx, hy = X[-1]+44*C(th[-1]), Y[-1]+44*S(th[-1])
    tete = el(0, 0, 58, 60, INK)+L_([(-40, -44), (-58, -12), (-78, 8, 1), (-60, 16), (-64, 30), (-44, 56), (0, 66), (30, 40), (20, -40)], INK)+el(56, -30, 34, 32, INK)+tr('M34 -40Q52 -58 76 -44', '#8a6a55', 5)+tr('M-22 -40Q6 -56 34 -36', '#8a6a55', 5)
    q += g(f'translate({hx:.1f} {min(hy, SOLS-54):.1f}) rotate({a:.1f})', tete)
    q += tr(f'M{X[52]:.1f} {Y[52]:.1f}L{hx:.1f} {min(hy, SOLS-54):.1f}', INK, 46)+tr(f'M{av[57][0]:.1f} {av[57][1]:.1f}L{ar[57][0]:.1f} {ar[57][1]:.1f}', '#fdf5e2', 11)     # la nuque, le col
    # son bras : la main au front, puis jetée en arrière
    j = rampe(20.46, 20.86, t); b = math.degrees(th[52]); a1 = math.radians(mix(b-118, -150, j)); a2 = math.radians(mix(b+24, -108-10*S(9*(t-20.9))*math.exp(-6*max(0, t-20.9)), j))
    if t > 20.86: v = _f(20.86, 21.04, t)**2; a1 = mix(math.radians(-150), math.radians(-176), v); a2 = mix(a2, math.radians(-184), v)
    e = (ep[0]+138*C(a1), ep[1]+138*S(a1)); m = (e[0]+126*C(a2), min(SOLS-14, e[1]+126*S(a2)))
    q += membre([ep, e, m], (32, 27, 17))+el(*m, 19, 19, '#fdf5e2')+main_ouverte(m[0]+14*C(a2), m[1]+14*S(a2), math.degrees(a2))
    # la tasse qu'elle tenait
    u = t-20.44; tx, ty = 292-90*max(0, u), 676-120*max(0, u)+1500*max(0, u)**2; ty = min(ty, SOLS-26); r_ = -260*min(max(0, u), .62)
    q += g(f'translate({tx:.1f} {ty:.1f}) rotate({r_:.1f})', p('M-40 -30H40Q38 26 12 30H-12Q-38 26 -40 -30Z', OR)+tr('M38 -18Q66 -14 34 12', OR, 10)+tr('M-40 -30H40', '#fdf5e2', 7))
    return q


def main_ouverte(x, y, a, sg=1):
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale(1 {sg})', el(16, 0, 20, 16, PAP)+''.join(tr(f'M22 {d*.7:.0f}L{54-abs(d)*.5:.0f} {d*1.3:.0f}', PAP, 9) for d in (-13, -4, 5, 13))+tr('M8 -8L24 -30', PAP, 9))


COUPS = (22.02, 22.62, 23.12)
FX = -520                                                   # le père, dans le salon (la mère est autour de 400)
def bras_pere(t):
    """La main et l'angle de la canne : levée derrière la tête, puis abattue vers la porte."""
    lv = rampe(21.30, 21.72, t); fr = 0
    for i, u in enumerate(COUPS): lv = min(lv, 1-_f(u-.13, u, t)**1.8) if t < u+.06 else (rampe(u+.08, u+.34, t) if i < 2 else 0); fr += amorti(t-u, 1, 15, 44)
    return lv, fr


def pere(t):
    lv, fr = bras_pere(t)
    def canne_(main):
        an = math.radians(mix(-238, 14, lv)+fr*5); ux, uy = C(an), S(an); return canne(main[0]-ux*44, main[1]-uy*44, main[0]+ux*420, main[1]+uy*420, .95)
    return pere_pose(lv, fr, canne_)


def jambes(pas, h=-420, l=190, L=((62, 46, 33), 1.0), am=118):
    """Deux jambes qui marchent vers la gauche ; pas : la phase. Renvoie (jambe arrière, jambe avant, rebond)."""
    R_ = []; rb = 9*abs(S(pas))
    for d in (math.pi, 0):
        f = pas+d; x, y = -am*C(f), -46-58*max(0, S(f)); hip = (0, h-rb); R_.append(membre([hip, pli(hip, (x, y), l, l, 1), (x, y)], L[0])+g(f'translate({x+7:.1f} {y+46:.1f}) scale({L[1]})', soulier(0, 0, -1, -26*max(0, S(f)))))
    return R_[0], R_[1], rb


def pere_pose(lv, fr=0, objet=None, fin=-205, pas=None, avec_jambes=True):
    """Le père, de profil vers la gauche. Origine : le sol entre ses pieds. lv : 1 = bras levé derrière la tête, 0 = bras abattu."""
    pen = mix(-9, 6, lv)+fr*1.5
    q = membre([(34, -420), (78, -222), (120, -46)], (62, 46, 33))+soulier(128, 0, -1)+membre([(-24, -420), (-104, -236), (-112, -46)], (64, 48, 34))+soulier(-104, 0, -1)
    q += tr('M78 -380L122 -222L150 -70', OR, 7)
    rb = 0
    if pas is not None: a_, b_, rb = jambes(pas); q = a_+b_
    if not avec_jambes: q = ''
    h = L_([(34, -762, 1), (92, -722), (126, -600), (112, -470), (132, -342, 1), (10, -322), (-112, -346, 1), (-126, -450), (-134, -560), (-104, -690), (-50, -752, 1)], INK)
    h += tr('M108 -684Q134 -590 104 -476L118 -360', OR, 7)+''.join(el(-104-(8 if i == 1 else 0), -640+80*i, 9, 9, OR) for i in range(4))
    T = [(-20, -240, 1), (-44, -262), (-46, -304), (-14, -330), (22, -318), (32, -286, 1), (50, -266, 1), (34, -260, 1), (62, -240), (30, -238), (24, -214), (6, -196, 1), (-24, -196, 1)]
    h += g('translate(-8 -478) scale(-1.36 1.36)', L_(T, INK))+p('M-48 -762L44 -752L46 -730L-54 -742Z', OR)
    ep, main = main_pere(lv, fin); co = pli(ep, main, 176, 170, 1 if lv > .55 else -1)
    if objet: h += objet(main)
    d = math.atan2(main[1]-co[1], main[0]-co[0]); po = (main[0]-30*C(d), main[1]-30*S(d))
    if .80 < lv < .92: h += el(32, -795, 16, 16, INK)         # le jour entre la nuque et le bras, pendant le geste
    h += membre([ep, co, po], (56, 44, 29))+tr(f'M{ep[0]+20:.0f} {ep[1]+44:.0f}Q{co[0]+30:.0f} {co[1]+40:.0f} {co[0]+14*C(d)-8:.0f} {co[1]+38:.0f}', CAR, 6)
    h += g(f'translate({main[0]:.1f} {main[1]:.1f}) rotate({math.degrees(d):.1f})', p('M-46 -30H-26V30H-46Z', OR)+L_([(-26, -28), (8, -34), (32, -20), (32, 20), (8, 32), (-26, 28)], PAP)+tr('M8 -18H28M8 -4H31M8 10H29', INK, 5))
    return q+g(f'translate(0 {-rb:.1f}) rotate({pen:.2f} 0 -400)', h)


def main_pere(lv, fin=-205):
    ep = (14, -690); R = 344-44*((lv-.55)/.55)**2; a = math.radians(mix(fin, -58, lv)); return ep, (ep[0]+R*C(a), ep[1]+R*S(a))


def fuite(t):
    """Gregor, dans sa chambre, tourné vers le père ; il recule d'un tiers à chaque coup. Coordonnées de la porte (0 à 430). Toujours dedans, derrière le battant."""
    from lot2 import gros                                   # le même insecte qu'aux plans 14 et 21
    n = sum(sort(u-.02, u+.24, t) for u in COUPS); v = sum(S(math.pi*_f(u-.02, u+.24, t)) for u in COUPS)
    return g(f'translate({60-132*n:.1f} -4) scale(-.92 .92)', gros(t, v, rampe(21.7, 22.0, t))).replace(INK, '#1a5a44')


def salon(t, dcx=0, courant=''):
    """Coordonnées du plan 10 ; la caméra part ensuite vers la gauche, jusqu'à la porte de Gregor."""
    k = douce(21.04, 21.46, t); f = _f(23.18, 23.46, t)**1.7; cx = mix(190*rampe(20.52, 20.98, t), -1330, k)+dcx
    s = mur(PAP, '#ead9b4', -1500, 1300, -150, SOLS)+p(f'M{-1500} -400H1300V-160L-1500 640Z', '#d9bd86', op=.75)
    s += p(f'M-1500 {SOLS-70}H1300V{SOLS}H-1500Z', '#fdf5e2')+tr(f'M-1500 {SOLS-70}H1300', '#d9bd86', 6)+p(f'M-1500 {SOLS}H1300V1500H-1500Z', OR)+tr(f'M-1500 {SOLS}H1300', INK, 8)
    for i in range(-16, 16): s += tr(f'M{-130+i*110-cx*0} {SOLS}L{-130+i*190} 1500', ORF, 6)
    s += lampe(760, -10, 130, 3*S(2.1*t)+(6*S(9*(t-20.95))*math.exp(-2.5*(t-20.95)) if t > 20.95 else 0))
    # la porte de la chambre : elle s'ouvre vers l'intérieur, gonds à droite
    x = -1262
    if f >= 1: s += porte_salon(x, SOLS)
    else:
        from lot2 import battant                             # la même porte épaisse qu'au plan 21
        s += battant(x, SOLS, 1, f, fuite(t) if t > 21 else '', None)[0]
    if t < 21.5: s += (el(690, SOLS+8, 330*rampe(20.6, 20.95, t), 15, '#8f3515') if t > 20.62 else el(400, SOLS+7, 172, 12, '#8f3515'))+mere(t)
    s += courant
    if t > 21:
        a = 0
        s += el(FX+24-a, SOLS+10, 212, 16, '#8f3515')+g(f'translate({FX-a:.1f} {SOLS+4}) scale(.84)', pere(t))
    sec = sum(amorti(t-u, 9, 13, 50) for u in COUPS)+amorti(t-20.95, 6, 13, 46); z = 1+.03*_f(20.3, 21.0, t)*(1-k)+.045*_f(21.5, 23.4, t)
    return g(f'translate({540} {700+sec:.1f}) scale({z:.4f}) translate({-540-cx:.1f} -700)', s)


def plan911(t): return escalier(t) if t < 20.42 else salon(t)


def plan12(t):
    """La porte a claqué : l'orange s'éteint, il ne reste que le rai. Personne derrière."""
    u = t-23.4667; a = 15*math.exp(-7*u); s = p('M-300 -900H1400V1500H-300Z', INK)+bas_de_porte(.15)
    s += clip(f'M-300 {RAI}H1400V{RAI+mix(700, 90, sort(0, .3, u)):.0f}H-300Z', plancher(OR, ORF, '#8f3515', 640))
    s += p(f'M-300 {RAI-JOUR}H1400V{RAI+3}H-300Z', '#ff9a63')
    r = random.Random(12)
    for i in range(34):
        x, v, d = r.uniform(20, 1060), r.uniform(.5, 1.2), r.uniform(3, 8); y = RAI-190+r.uniform(-20, 20)+u*420*v+240*u*u; s += el(x+18*S(5*u+i), y, d, d*.8, SAB if y < RAI else OR, op=round(max(0, 1-u*1.1), 2)) if y < 900 else ''
    return g(f'translate({540+a*S(75*u):.1f} {640+a*.7*S(61*u):.1f}) scale(1.03) translate(-540 -640)', s)


def dessin(t):
    if t < 4.95: return lit3(t)
    if t < 5.66: return plan3(t)
    if t < 6.52: return plan34(t)
    if t < 14.86: return plan45(t)
    if t < FIN7: return plan7(t)
    if t < 19.24: return plan8(t)
    if t < 23.46: return plan911(t)
    return plan12(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else: rendre(dessin, OUT, 0, 24.14)
