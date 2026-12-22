"""Livre 2 · plans 15 à 29 en affiche, raccords compris. PYTHONPATH=outils python3 …/lot2.py [instants…]"""
from lot1 import *
from pistes import BUSTE, buste
from affiche import _f
OUT = 'out/camus-lot2'
LUM = '#ffe9b0'


# ------------------------------------------------------------ 15 : la lettre ; le dernier trait devient l'horizon
LIG = [(32.10, 32.95, 210, 210, 860), (33.05, 33.95, 280, 190, 900), (34.05, 34.72, 350, 190, 700)]
def ecrit(t):
    """Traits d'encre et position de la plume."""
    q = ''; pos = (210, 210)
    for a, b, y, x0, x1 in LIG:
        f = _f(a, b, t)
        if f <= 0: break
        P = [(x, y-abs(S(x*.085))*24-9*S(x*.21)*(1 if int(x*.011) % 3 else -1)) for x in np.arange(x0, mix(x0, x1, f)+1, 5) if S(x*.031) > -.93]
        seg = []; 
        for u, v in zip(P, P[1:]+[(1e9, 0)]):
            seg.append(u)
            if v[0]-u[0] > 9: q += fil(seg, BF, 7); seg = []
        pos = P[-1] if P else (x0, y)
    f = _f(34.95, 35.55, t)
    if f > 0: x = mix(150, 1180, f**1.4); q += tr(f'M{mix(150, -80, f):.0f} 420L{x:.0f} 420', BF, mix(8, 12, f)); pos = (x, 420)
    elif t > 34.72: k = rampe(34.72, 34.95, t); pos = (mix(pos[0], 150, k), mix(pos[1], 420, k)-60*S(math.pi*k))
    return q, pos


def plan15(t):
    ouv = douce(35.15, 35.85, t); x0, x1, y0 = mix(110, -60, ouv), mix(970, 1140, ouv), mix(110, -80, ouv); s = fond(BN)
    for i in range(6): s += tr(f'M-20 {150+i*250}Q500 {130+i*250+10*S(i)} 1100 {160+i*250}', '#14305a', 7)
    s += p(f'M{x0+22:.0f} {y0+26:.0f}H{x1+22:.0f}V1500H{x0+22:.0f}Z', '#071223')+p(f'M{x0:.0f} {y0:.0f}H{x1:.0f}V1500H{x0:.0f}Z', CR)
    e = sort(32.3, 33.9, t)-rampe(34.75, 35.35, t); r = g(f'translate({mix(180, 430, e)+8*S(1.3*t):.1f} {mix(2700, 1980, e):.1f}) rotate({4*S(.9*t):.2f}) scale(-1.9 1.9)', homme(t=t, vide=SAB)+g('translate(0 -716)', chapeau().replace(INK, SAB).replace(JA, '#d3bd88')))
    s += clip(f'M{x0:.0f} {y0:.0f}H{x1:.0f}V1500H{x0:.0f}Z', r)
    q, (x, y) = ecrit(t); haut = -560*douce(35.3, 35.9, t); a, b = q.rsplit('<path', 1) if t > 34.95 and '<path' in q else (q, '')
    s += g(f'translate(0 {haut:.1f})', a)+('<path'+b if b else '')
    d = rampe(35.35, 35.9, t); s += p(f'M-60 420H1160V{420+1000*d:.0f}H-60Z', JA) if d > 0 else ''
    sortie = 500*rampe(35.5, 35.85, t); w = 3*S(23*t)*(t < 35.5)
    plume = p('M0 0L-15 -46L-13 -84H13L15 -46Z', JA)+tr('M0 -10V-52', JF, 5)+p('M-19 -84H19L25 -330Q0 -346 -25 -330Z', INK)+p('M-20 -110H20V-98H-20Z', JA)
    poing = p(poly(lissage([(330, 60), (150, -96), (40, -150), (-20, -170), (-40, -150), (-26, -128), (4, -120), (-22, -100), (-10, -78), (22, -84), (30, -50), (62, -46), (96, -30), (170, 60), (262, 170, 1), (400, 60, 1)], 8)), INK)+p(poly([(232, 40), (330, -40), (760, 420), (520, 640)]), BL)+p(poly([(232, 40), (330, -40), (346, -22), (244, 66)]), BF)
    return s+g(f'translate({x+sortie:.1f} {y+w+sortie:.1f}) rotate({22+2*S(17*t)*(t < 35):.1f})', plume)+g(f'translate({x+sortie+36:.1f} {y+w+sortie+16:.1f})', poing)


# ------------------------------------------------------------ 18 et 19 : le jaune ronge tout ; la lame
def cam17(x, y, t): z = z17(t); return 540+(x-540)*z, 760+(y-760)*z
def fil_(t): return 1+3.4*douce(41.95, 42.78, t)*(1-sort(42.80, 43.0, t))     # les corps s'étirent en deux fils, puis reviennent
def plan18(t):
    if t < 42.05: s = plage(t, seules=True)
    else: s = fond(JA)
    f = _f(41.50, 42.10, t); R = mix(214+32*_f(38.4, 41.7, t), 1500, f**2.2)*z17(t); x, y = cam17(470, 326, t); bas = mix(cam17(0, 420, t)[1], 1500, _f(41.46, 41.92, t)**2)              # le soleil déborde sur la mer depuis l'horizon
    s += clip(f'M-900 -1500H2100V{bas:.1f}H-900Z', el(x, y, R, R, JA)) if f > 0 else ''
    k = 1-.74*rampe(41.95, 42.75, t); tr_ = 5*S(31*t)*rampe(41.95, 42.5, t); ke = .30*z17(t)
    for (x, y), h, sens in ((cam17(268, 900, t), homme(t=t, allure=M1.corps(t)), -1), (cam17(806, 868, t), homme(t=t+1, allure=M2.corps(t), vide=teinte(PAP, CR, _f(41.45, 41.95, t))), 1)):
        e = fil_(t); s += g(f'translate({x+tr_*sens:.1f} {y+105*(e-1):.1f}) scale({sens*ke*k:.4f} {ke*e:.4f})', h)
    return s


def plan19(t):
    a = sort(42.80, 43.02, t); s = fond(JA); z = 1+.05*_f(42.8, 44, t)
    x, y = cam17(268, 900, t); s += g(f'translate({x+2*S(31*t):.1f} {y+105*(fil_(t)-1):.1f}) scale({-.078*z17(t):.4f} {.30*z17(t)*fil_(t):.4f})', homme(t=t, allure=M1.corps(41.6)))
    l = mix(60, 690, a); an = 17+1.2*S(3*t)
    lame = p(f'M0 -58H{-l*.62:.0f}Q{-l*.9:.0f} -52 {-l:.0f} 26Q{-l*.7:.0f} 56 0 58Z', CR)+p(f'M0 14H{-l*.70:.0f}Q{-l*.9:.0f} 16 {-l:.0f} 26Q{-l*.7:.0f} 56 0 58Z', BL)+tr(f'M-20 -36H{-l*.55:.0f}', SAB, 7)
    manche = p('M-14 -84H26V84H-14Z', JF)+p('M20 -62Q150 -84 300 -58Q420 -44 560 -70V80Q410 104 290 74Q150 50 20 66Z', INK)+''.join(el(u, 4, 15, 15, JA) for u in (110, 250, 390))
    e = _f(43.12, 43.62, t); xe = mix(-30, -l*.86, e); ec = S(math.pi*e)
    eclat = g(f'translate({xe:.0f} -20) rotate({40*e:.0f}) scale({.78*ec:.3f})', p('M0 -210Q12 -12 150 0Q12 12 0 210Q-12 12 -150 0Q-12 -12 0 -210Z', '#ffffff')) if 0 < e < 1 else ''
    return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s+g(f'translate({mix(1180, 905, a):.1f} {mix(985, 905, a):.1f}) rotate({an:.2f})', lame+manche+eclat))


# ------------------------------------------------------------ 21 → 22 : les trous deviennent les juges
JUGE = [(0, -118, 1), (-46, -116, 1), (-50, -66, 1), (-37, -62), (-38, -14), (-20, 26), (-22, 48), (-84, 74), (-112, 130), (-122, 330, 1), (0, 330), (122, 330, 1), (112, 130), (84, 74), (22, 48), (20, 26), (38, -14), (37, -62), (50, -66, 1), (46, -116, 1)]
PJ = [(540, 372, 1.12), (720, 420, .98), (360, 420, .98), (890, 470, .92), (190, 470, .92)]
@lru_cache(None)
def _trou(i):
    x, y, r = (1000*v for v in TROUS[i]); return trou(i, 90).split('d="')[2].split('"')[0]
@lru_cache(None)
def _formes(i):
    a = contour([tuple(map(float, q.split())) for q in _trou(i).strip('MZ').split('L')], 90); x, y, k = PJ[i]; return a, contour([(x+k*u, y+k*v) for u, v in lissage(JUGE, 6)], 90)


def tribunal(t, k=1):
    """k : 0 = le soleil percé, 1 = la cour."""
    s = fond(teinte(NUIT, BF, k)); X, Y, R = 540, mix(440, 400, k), mix(388, 356, k)
    s += ''.join(p(f'M{x} -10H{x+120}V1010H{x}Z', '#123f75', op=k) for x in (-40, 190, 770, 1000)) if k > .02 else ''
    s += el(X, Y, R, R, JA); b = 1000*(1-sort(.25, 1, k))
    for i in (3, 4, 1, 2, 0):
        A, B = _formes(i); A = np.c_[X+A[:, 0]*R/1000, Y+A[:, 1]*R/1000]; u = rampe(.10+.05*i, .75+.05*i, k); hoche = 5*S(1.9*t+i*1.7)*k
        s += p(poly(A*(1-u)+(B+[0, hoche])*u), INK)
        if u > .9: x, y, kk = PJ[i]; s += p(f'M{x-13*kk:.0f} {y+hoche+50*kk:.0f}h{26*kk:.0f}l{10*kk:.0f} {92*kk:.0f}h{-46*kk:.0f}Z', CR)+p(f'M{x-50*kk:.0f} {y+hoche-84*kk:.0f}h{100*kk:.0f}v{14*kk:.0f}h{-100*kk:.0f}Z', JA)
    e = p('M-20 640H1100V1010H-20Z', BL)+p('M-20 620H1100V660H-20Z', '#4a8ad6')+p('M-20 1010H1100V1500H-20Z', BN)+''.join(p(f'M{x} 700H{x+170}V960H{x}Z', BF) for x in (40, 245, 665, 870))
    e += p('M455 690H625V970H455Z', BF)+tr('M540 730V920M480 760H600M500 920H580', JA, 9)+''.join(tr(f'M{x} 762L{x-24} 830H{x+24}Z', JA, 6)+p(f'M{x-30} 830H{x+30}Q{x} 866 {x-30} 830Z', JA) for x in (482, 598))
    return s+g(f'translate(0 {b:.0f})', e)


def plan22(t):
    k = _f(47.60, 48.35, t); s = tribunal(t, k)
    if k < 1: s += g(f'translate(0 {1100*rampe(0, .8, k)**1.5:.0f})', g(f'translate({540} {440}) scale({mix(.965, .965, k):.3f}) translate(-540 -440)', sol21(t)))
    bas = 700*(1-sort(47.95, 48.5, t)); f = rampe(49.25, 49.95, t)
    q = p('M836 760H1016V1190H836Z', '#081528')+p('M850 774H1002V1190H850Z', LUM)+g('translate(926 1186) scale(.46)', homme(t=t, vide='#ffffff'))
    q += p('M850 1190H1002L1040 1290H860Z', LUM, op=1-f) if f < 1 else ''
    q += p(f'M1002 774L{mix(1046, 850, f):.0f} {774-22*(1-f):.0f}V{1190+34*(1-f):.0f}L1002 1190Z', BL)+el(mix(1034, 872, f), 992, 8, 10, JA)
    q += dos(400, 1130, 2.0, INK, BL)+p('M150 1250H650V1274H150Z', JA)+''.join(tr(f'M{x} 1270V1400', JA, 10) for x in range(170, 650, 58))
    s += g(f'translate(0 {bas:.0f})', q); z = 1+.022*max(0, t-48.3); return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s)


# ------------------------------------------------------------ 23 : le théâtre d'ombres
OBJ = [(50.42, 51.40, 'c'), (51.40, 52.42, 'g'), (52.42, 53.52, 't'), (53.52, 54.36, 'h')]
def objet(n, t):
    if n == 'c': return g('translate(0 110) scale(.74)', cercueil().replace(JA, INK).replace(JO, INK).replace('#4a4448', INK)+tr('M-390 -200H390', LUM, 7)+tr('M-430 -144H430', LUM, 7))
    if n == 'g': return g('translate(-250 90) rotate(-18)', p('M0 -26H500V26H0Z', INK)+tr('M150 -26V26', LUM, 8)+tr('M466 -26V26', LUM, 8))+fumee(232, -80, t, 330, INK, 1.9, 1)
    if n == 't': return g('translate(-20 190) scale(.92)', p('M-300 -400Q-290 -60 -120 -24H120Q290 -60 300 -400Q0 -372 -300 -400Z', INK)+tr('M268 -330Q440 -340 420 -210Q404 -110 224 -112', INK, 44)+el(0, 0, 400, 34, INK))+''.join(fumee(a, -190, t+a, 210, INK, 1.4, 1) for a in (-120, 0, 120))
    return g(f'translate(0 {90-26*abs(S(6*t)):.0f}) rotate({8*S(6*t):.1f}) scale(3.9)', chapeau().replace(JA, LUM))


def plan23(t):
    k = sort(50.1, 50.6, t); s = ''
    s = fond(teinte(BF, BN, k))+el(540, mix(400, 500, k), mix(356, 440, k), mix(356, 440, k), teinte(JA, LUM, k)); q = ''
    for a, b, n in OBJ:
        if a-.02 <= t < b+.30: x = 540+1000*(1-sort(a, a+.34, t))-1000*rampe(b-.04, b+.28, t)-26*(t-(a+b)/2); q += g(f'translate({x:.1f} 500)', objet(n, t))
    s += clip(rond(540, 500, 438), q)
    if k < 1: s += g(f'translate(0 {1000*k:.0f})', ''.join(p(poly([(PJ[i][0]+PJ[i][2]*u, PJ[i][1]+PJ[i][2]*v) for u, v in lissage(JUGE, 6)]), INK) for i in range(5))+p('M-20 640H1100V1500H-20Z', BL))
    m = 700*(1-k); d = '#17406f'
    e = p('M-20 1010H1100V1040H-20Z', BL)+p('M-20 1040H1100V1500H-20Z', d)
    e += p('M470 1010L486 930H594L610 1010Z', INK)+p('M500 930L512 900H568L580 930Z', JA)+p(f'M514 898L{110} 640H970L566 898Z', LUM, op=(.13+.02*S(9*t))*rampe(50.45, 50.6, t))
    e += g('translate(930 1004) scale(1.55)', g('rotate(4)', revolver()))+tr('M900 1006Q930 1050 958 1062', CR, 5)+p('M946 1052L1010 1066L998 1112L936 1098Z', CR)
    for i, x in enumerate((150, 540, 930)): y = 1240+6*S(1.7*t+2*i); e += g(f'translate({x} {y:.0f}) scale(1.5)', p(poly([v[:2] for v in lissage(JUGE, 6)]), '#081426')+p('M-50 -84H50V-68H-50Z', JA))
    return s+g(f'translate(0 {m:.0f})', e)


# ------------------------------------------------------------ 24 et 25 : le cœur ; le couperet
COEUR = 57.42
def plan24(t):
    k = sort(54.28, 54.9, t); r = mix(438, 1300, k); s = fond(BN)+el(540, 500, r, r, teinte(LUM, PAP, k))
    s += clip(rond(540, 500, r), p('M-10 -10H700L-10 1100Z', CR)+p('M-10 1180H1100V1400H-10Z', JO)+p('M-10 1180H1100V1194H-10Z', JF))
    e = sort(54.35, 55.0, t); u = t-COEUR; rec = amorti(u, 22, 7, 24)
    s += g(f'translate({360-rec:.1f} {mix(1500, 470, e)+4*S(2.2*t):.1f}) rotate({-2+1.5*S(1.1*t)-rec*.1:.2f}) scale(-2.75 2.75)', buste(BF)+p(poly(lissage([(-112, 170, 1), (-120, 420, 1), (140, 420, 1), (132, 176, 1)], 4)), BF))
    if u > 0: s += g(f'translate({372-rec:.1f} 1010) scale({.72+.03*S(5*t):.3f})', g('translate(100 60)', trou(0, TIRS[0]+u)))
    a = sort(54.55, 55.35, t); ph = 1.2*S(5.3*t)*(t < 57.3); pt = rampe(56.9, 57.36, t); x = mix(1700, 985, a)+8*S(1.9*t)
    q = p(poly(lissage([(-60, -20, 1), (-130, 60), (-170, 260), (-190, 1000, 1), (400, 1000, 1), (400, 40, 1), (90, -30, 1)], 8)), INK)+g('translate(-6 -170) scale(2.0)', L_(TETE, INK))+p('M-112 -262L-100 -400H92L98 -262Z', INK)+p('M-114 -292H100V-262H-114Z', JA)+p('M-96 -26L-40 -40L-30 150L-120 170Z', CR)+tr('M-90 40L-34 30M-100 96L-32 84', SAB, 5)
    an = mix(12, -21, pt)+ph*3; bras_ = p(poly(lissage([(120, -70, 1), (-120, -62), (-300, -46, 1), (-330, 150, 1), (-120, 170), (120, 130, 1)], 8)), INK)+p('M-300 -46L-330 150L-352 146L-322 -46Z', CR)+p(poly(lissage([(-326, 14, 1), (-392, 4), (-420, 14), (-520, 16), (-524, 38), (-428, 46), (-400, 84), (-330, 92, 1)], 8)), INK)
    q += tr('M10 220L-20 1000M120 200L150 1000', '#3b3539', 9)+g(f'translate(40 {300}) rotate({an:.2f})', bras_)
    return s+g(f'translate({x:.1f} 470)', q)


LUC = [(690, 150), (850, 150), (850, 330), (690, 330)]
RESTE = [(-10, 880), (330, 1110), (650, 1370), (-10, 1370)]
def plan25(t):
    f = _f(58.70, 58.98, t)**2.2; g_ = _f(59.14, 59.30, t)**2; choc = amorti(t-58.98, 16, 11, 50)+amorti(t-59.30, 20, 11, 50)
    y0 = mix(-900, 420, f)+(RESTE[0][1]-420)*g_; y1 = mix(-300, 1000, f)+(1730-1000)*g_; k = douce(59.44, 59.95, t)
    s = plan24(min(t, 59.3)) if k <= 0 else fond(BN)
    if k <= 0:
        s = g(f'translate(0 {choc:.1f})', s)+p(f'M-20 -1500H1100V{y1+choc:.1f}L-20 {y0+choc:.1f}Z', BN)+p(f'M-20 {y0+choc-46:.1f}L1100 {y1+choc-46:.1f}V{y1+choc:.1f}L-20 {y0+choc:.1f}Z', '#c9d6e8')+tr(f'M-20 {y0+choc-56:.1f}L1100 {y1+choc-56:.1f}', BL, 8)
        return s
    yb = lambda x: 880+(1730-880)*(x+20)/1120
    A = [(-20, yb(-20)), (320, yb(320)), (640, 1370), (-20, 1370)]
    return s+p(poly([(mix(a[0], b[0], k), mix(a[1], b[1], k)) for a, b in zip(A, LUC)]), teinte(JA, JA, k))


# ------------------------------------------------------------ 26 : la cellule ; 27 : la nuit
def aumonier(t, pas):
    b = 7*S(pas); q = L_([(-22, -590, 1), (-58, -540), (-66, -400), (-88, -160), (-112+b, -6, 1), (0, 4), (118+b, -6, 1), (92, -200), (66, -420), (58, -540), (24, -590, 1)], INK)+tr('M-20 -560L-36 -20', '#3b3539', 7)
    q += membre([(0, -540), (-70, -450), (-122, -540+20*S(pas))], (27, 23, 14), INK)+g(f'translate(-126 {-560+20*S(pas):.0f}) rotate(-14)', p('M-6 -70H6V20H-6ZM-28 -48H28V-36H-28Z', JA))
    return q+g('translate(2 -654) rotate(-6)', L_(TETE, INK))+p('M-30 -604L30 -612L32 -590L-30 -582Z', CR)+g('translate(2 -716)', p('M-92 6Q0 26 92 6Q86 -10 52 -10Q50 -58 0 -58Q-50 -58 -52 -10Q-86 -10 -92 6Z', INK))


def cellule(t):
    s = fond(BL); r = random.Random(5)
    for y in range(-60, 1100, 116):
        for x in range(-120, 1160, 232): s += tr(f'M{x+(116 if y//116 % 2 else 0)} {y}v116', BF, 6)
        s += tr(f'M-20 {y}H1100', BF, 6)
    ou = sort(59.9, 60.35, t); s += p(poly([(mix(770, 60, ou), mix(330, 330, ou)), (mix(770, 700, ou), mix(330, 420, ou)), (mix(770, 640, ou), 1130), (mix(770, 20, ou), 1130)]), JA)
    cri = rampe(61.28, 61.55, t)*(1-.0*rampe(62.0, 62.2, t))*(1+.10*S(38*t)); gr = mix(1.75, 2.35, rampe(60.2, 61.7, t)); e = sort(60.1, 60.6, t)
    b = L_(BUSTE, INK, 12)+p(poly([(-64, 21-6*cri), (-14+4*cri, 33), (-58, 34+26*cri)]), JA)*(1 if cri > .02 else 0)+membre([(100, 150), (196, 60-30*cri), (150, -70-20*cri)], (34, 28, 17), INK)+membre([(-84, 156), (-178, 80-30*cri), (-140, -50-24*cri)], (34, 28, 17), INK)
    s += clip(poly([(mix(770, 60, ou), 330), (mix(770, 700, ou), mix(330, 420, ou)), (mix(770, 640, ou), 1130), (mix(770, 20, ou), 1130)]), g(f'translate({360+4*S(34*t)*cri:.1f} {mix(1500, 1130-250*gr, e):.1f}) rotate({9*cri:.1f}) scale({-gr:.3f} {gr:.3f})', b))
    s += p('M-20 1130H1100V1500H-20Z', BN)+p('M676 136H864V344H676Z', BN)+p(poly(LUC), JA)+''.join(tr(f'M{x} 150V330', BN, 13) for x in (730, 770, 810))
    f = 1-rampe(61.86, 61.98, t); s += p('M876 620H1084V1130H876Z', BN)+p('M892 636H1068V1130H892Z', '#081528')
    pas = 9.5*t; x = mix(700, 985, rampe(60.35, 61.75, t)); a = g(f'translate({x+3*S(20*t)*cri:.1f} {1130-6*abs(S(pas))+20:.1f}) scale(.60)', aumonier(t, pas))
    if t > 61.55: a = clip('M700 500H1068V1200H700Z', a)
    porte = p(f'M1068 636L{mix(892, 1150, f):.0f} {636-30*f:.0f}V{1130+44*f:.0f}L1068 1130Z', BF)+tr(f'M{mix(930, 1130, f):.0f} 760h{60*(1-f):.0f}M{mix(930, 1130, f):.0f} 1010h{60*(1-f):.0f}', JA, 9)
    s += a+porte if t < 61.86 else (a if f > .5 else '')+porte
    c = amorti(t-61.98, 9, 9, 50); return g(f'translate({c:.1f} 0)', s)


@lru_cache(None)
def _ciel():
    r = random.Random(27); return [(r.uniform(-900, 900), r.uniform(-900, 900), r.choice((3, 3.5, 4, 5, 7)), r.uniform(0, 6), r.random()) for _ in range(300)]


def etoiles(t, op=1):
    q = ''; a = math.radians(3.2*(t-62)); cx, cy = 540, 420
    for x, y, r, ph, u in _ciel():
        X, Y = cx+x*C(a)-y*S(a), cy+x*S(a)+y*C(a)
        if Y > 1010 or not -20 < X < 1100 or Y < -20: continue
        k = (.72+.28*S(3.1*t+ph*3))*op
        if r > 6: q += g(f'translate({X:.1f} {Y:.1f}) rotate({12*S(t+ph):.0f}) scale({.20*k:.3f})', p('M0 -170Q14 -14 170 0Q14 14 0 170Q-14 14 -170 0Q-14 -14 0 -170Z', JA if u < .5 else CR))
        else: q += el(X, Y, r*k, r*k, CR if u > .25 else JA)
    return q


def nuit(t):
    z = mix(1.42, 1.0, douce(62.5, 65.6, t)); s = fond(BN); a = math.radians(3.2*(t-62))
    s += g(f'rotate({3.2*(t-62):.2f} 540 420)', p('M-700 700C-200 520 300 480 700 240S1300 -300 1700 -420V-160C1400 -40 1100 320 760 500S-100 800 -700 980Z', '#13294d'))+etoiles(t)
    s += p('M-300 1010H1400V1030H-300Z', '#2b63a8')+p('M-300 1020H1400V1700H-300Z', '#0f2f5c')+vagues(t, 1030, 1110, '#2b63a8')+p('M-300 1112Q300 1096 700 1108T1400 1100V1800H-300Z', '#091830')
    lit = p('M-190 -40H190V-8H-190Z', CR)+p('M-190 -8H190V8H-190Z', SAB)+tr('M-176 4V64M176 4V64', PAP, 11)+tr('M-190 -40V-84M190 -40V-100', PAP, 11)+L_([(112, -44), (120, -66), (176, -68), (184, -44)], '#ffffff')
    s += g('translate(560 1170)', el(0, 66, 230, 14, '#050d1c')+lit+g(f'translate(-26 -40) scale(.50 {.50+.006*S(2*t):.4f})', gisant(INK)+L_([(-40, -84), (60, -92), (160, -106), (222, -92), (236, -40), (100, -36), (-44, -40)], BL)))
    return g(f'translate(540 1020) scale({z:.4f}) translate(-540 -1020)', s)


def plan2627(t):
    if t < 62.30: return cellule(t)
    u = _f(62.30, 63.15, t); s = nuit(t)
    if u < 1:                                                  # les murs s'abaissent comme un décor
        s += g(f'translate(0 {1500*u**2.1:.0f}) rotate({2.5*u:.2f} 0 1360)', cellule(62.25)+p('M-20 -30H1100V0H-20Z', '#4a8ad6'))
    return s


# ------------------------------------------------------------ 28 : ce qui reste sur la plage ; 29 : la larme
def plan28(t):
    m = 26*S(1.5*(t-65.6)); so = sort(65.5, 67.6, t); s = fond(teinte('#17427f', BL, so)); y = mix(900, 470, so)-9*(t-67)
    s += g(f'translate(700 {y:.1f}) scale(.27)', el(0, 0, 1000, 1000, JA)+''.join(trou(i, 90) for i in range(5)))+p('M-20 690H1100V1000H-20Z', BF)+vagues(t, 700, 880)
    f = lambda d: f'M-40 {930+d+m:.1f}C160 {900+d+m*.8:.1f} 380 {884+d+m:.1f} 600 {900+d+m*1.2:.1f}S960 {868+d+m:.1f} 1140 {850+d+m*.7:.1f}'
    s += p(f(0)+'V1500H-40Z', JF)+p(f(26-m*.3)+'V1500H-40Z', JA)+tr(f(0), CR, 18)+grains(-60, 1140, 1010, 1400, 34, 6, JO)
    v = homme(t=t, vide=PAP); lo = mix(1.5, 1.05, so); s += pose_(300, 1030, .44, v, v, -.62, lo*.85, '#fff4d6')
    z = 1+.03*(t-65.7); return g(f'translate(400 900) scale({z:.4f}) translate(-400 -900)', s)


def plan29(t):
    k = 8.6; X, Y = 650, 640; s = fond(BL)+p('M-20 1010H1100V1500H-20Z', BF)+vagues(t, 1020, 1330)
    s += g(f'translate({X} {Y+3*S(2*t):.1f}) rotate({1.2*S(1.3*t):.2f}) scale({k+.12*(t-68.4):.3f})', L_(TETE, INK, 16)+L_(CHEVEUX, '#1b2f52', 16)+p('M-20 86L50 78V120H-20Z', CR))
    e = rampe(68.42, 68.75, t); a = rampe(68.80, 69.32, t); c = max(0, t-69.32); x = 386-16*a-10*S(math.pi*a)-30*min(1, c*6); y = 548+250*a+2600*c*c+120*c; r = mix(78, 50, a)*(.2+.8*e)
    al = rampe(68.75, 69.15, t); n = 48; P = []                 # le disque s'étire en goutte
    for i in range(n):
        w = 2*math.pi*i/n; u, v = S(w), -C(w); pointe = max(0, -v)**2.2; P.append((x+r*u*(1-.55*al*pointe), y+r*v*(1+1.15*al*pointe)))
    return s+p(poly(P), JA)


def dessin2(t):
    if t < 35.62: return plan15(t)
    if t < 41.45: return plage(t, max(.004, sort(35.62, 36.45, t)))
    if t < 42.80: return plan18(t)
    if t < 43.98: return plan19(t)
    if t < 47.60: return plan2021(t)
    if t < 50.10: return plan22(t)
    if t < 54.28: return plan23(t)
    if t < 58.70: return plan24(t)
    if t < 59.92: return plan25(t)
    if t < 65.70: return plan2627(t)
    return plan28(t) if t < 68.42 else plan29(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin2, OUT, 0, 0, instants=A)
    else: rendre(dessin2, OUT, 32.02, 69.88)
