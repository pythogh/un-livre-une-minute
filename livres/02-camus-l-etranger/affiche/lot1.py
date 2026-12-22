"""Livre 2 · plans 1 à 14 en affiche, raccords compris. PYTHONPATH=outils python3 …/lot1.py [instants…]"""
import large as G
from large import *
from affiche import _f
OUT = 'out/camus-lot1'
CR = '#fffaf0'


def fumee(x, y, t, h=260, c=PAP, k=1, op=.9):
    """Un filet de fumée qui ondule et s'effile."""
    A, B = [], []
    for i in range(26):
        u = i/25; o = (10+34*u)*u**.6*S(5.2*u-2.3*t)*k+14*u*k*S(1.1*t); w = (3+13*S(math.pi*min(1, u*1.05))**.8*(1-.35*u))*k*.62
        A.append((x+o-w, y-h*u)); B.append((x+o+w, y-h*u))
    return p(poly(A+B[::-1]), c, op=op)


def vers(t, a, b, s, d):
    """Caméra : s, d = (échelle, x, y visés) au départ et à l'arrivée."""
    k = douce(a, b, t); z = zoom(s[0], d[0], k); w = (1/z-1/s[0])/(1/d[0]-1/s[0]) if abs(s[0]-d[0]) > 1e-6 else k
    return f'translate(540 640) scale({z:.4f}) translate({-mix(s[1], d[1], w):.2f} {-mix(s[2], d[2], w):.2f})'


# ------------------------------------------------------------ 1 : la machine tape
T1, T2 = 'MÈRE DÉCÉDÉE.', 'ENTERREMENT DEMAIN.'
FR = [.10+.055*i for i in range(13)]+[1.02+.044*i for i in range(19)]
def plan1(t):
    n = sum(t >= u for u in FR); u11 = .36*32; cw = 7.6*.6*u11
    lig = 0 if t < .90 else 1; col = min(n, 13) if lig == 0 else n-13; xl = 540-44*u11
    ret = rampe(.86, 1.0, t); sorti = douce(1.84, 2.12, t)
    dx = (mix(-.34*(min(n, 13)-6)*cw*.6, .34*9*cw*.6, ret) if t < 1.0 else -.34*(col-9)*cw*.6)*(1-rampe(1.80, 2.04, t))
    dy = mix(210, 0, ret); s = p(f'M{540-54*u11:.0f} -200H{540+54*u11:.0f}V1500H{540-54*u11:.0f}Z', CR)+tr(f'M540 -200V1500', SAB, .8*u11)
    for y, a, m in ((-30, T1, min(n, 13)), (-12, T2, max(0, n-13))):
        s += f'<text x="{xl:.1f}" y="{640+y*u11:.1f}" font-family="Courier New, Liberation Mono, DejaVu Sans Mono" font-weight="bold" font-size="{7.6*u11:.2f}" fill="{INK}">{a[:m]}</text>'
    s += tr(f'M{xl:.0f} {640+16*u11:.0f}H{540+20*u11:.0f}M{xl:.0f} {640+30*u11:.0f}H{540+34*u11:.0f}', SAB, 2*u11)
    q = fond(JA)+g(f'translate({dx:.1f} {dy:.1f})', s)
    # la corbeille de tiges, comme un soleil couché ; une tige part à chaque lettre
    cx, cy = 540, 1420; b = p('M-60 760H1140V1400H-60Z', INK)+p('M-60 760H1140V790H-60Z', BF)+el(cx, cy, 560, 560, JA)+el(cx, cy, 500, 500, INK)
    k = n-1; dv = _f(0, .07, t-FR[k]) if 0 <= k else 1
    for i in range(23):
        a = math.radians(-72+144*i/22); r1 = 535; act = k >= 0 and (k*7) % 23 == i and dv < 1 and t < 1.9
        if act: continue
        b += tr(f'M{cx+215*S(a):.0f} {cy-215*C(a):.0f}L{cx+r1*S(a):.0f} {cy-r1*C(a):.0f}', PAP, 11)+g(f'translate({cx+r1*S(a):.0f} {cy-r1*C(a):.0f}) rotate({math.degrees(a):.1f})', p('M-15 -16H15V16H-15Z', JA if i % 2 else PAP))
    b += el(cx, cy, 225, 225, JO)
    if k >= 0 and dv < 1 and t < 1.9:
        a = math.radians(-72+144*((k*7) % 23)/22); f = 1-dv; ex, ey = mix(cx+535*S(a), 548, f), mix(cy-535*C(a), 600, f)
        b += tr(f'M{cx+215*S(a):.0f} {cy-215*C(a):.0f}L{ex:.0f} {ey:.0f}', PAP, 13)+p(f'M{ex-20:.0f} {ey-24:.0f}h40v44h-40Z', JA)
    q += g(f'translate(0 {760*sorti:.1f})', b)
    return q+(g(f'translate({700*(1-rampe(1.80, 2.02, t)):.1f} 0)', g('translate(540 640) rotate(9) scale(11.52) translate(148 504)', PINCE)) if t > 1.80 else '')


# ------------------------------------------------------------ 3 : la place était une page ; le livre derrière les barreaux
K3 = .407
def page(x0, x1, sens):
    y0, y1 = 336, 940; m = (x0+x1)/2
    return p(f'M{x0} {y0}Q{m} {y0-26} {x1} {y0}V{y1}Q{m} {y1-26} {x0} {y1}Z', CR)


def livre(t):
    s = fond(JA)+grains(-60, 1140, 20, 1400, 60, 9, JO)+p('M40 396L1060 396L1130 1010L96 1010Z', JF)
    s += p('M22 330Q300 296 540 336Q780 296 1058 330V968Q780 934 540 968Q300 934 22 968Z', BL)+page(40, 540, -1)+page(540, 1040, 1)
    s += clip('M80 356H520V910H80Z', g(f'translate(80 356) scale({K3})', plan2(t)))
    s += f'<text x="580" y="412" font-family="Liberation Serif, Georgia, serif" font-size="33" fill="{INK}">Aujourd’hui, maman</text><text x="580" y="452" font-family="Liberation Serif, Georgia, serif" font-size="33" fill="{INK}">est morte.</text>'
    r = random.Random(2)
    for i in range(11): s += tr(f'M{580 if i % 4 else 610} {496+34*i}H{r.uniform(930, 1000) if i % 4 != 3 else 760:.0f}', '#a99a78', 8, .9)
    return s+p('M516 332Q530 330 540 336V968Q530 958 516 962Z', SAB)


CYP = [(74, 970, 420, 50), (208, 910, 560, 60), (342, 960, 20, 30), (476, 960, 10, 30), (610, 960, 10, 30), (744, 960, 20, 30), (878, 900, 470, 56), (1012, 950, 600, 62)]
def cypres(i, t, k):
    x, b, h, w = CYP[i]; q0 = _f(5.86+.05*i, 6.32+.05*i, t)**2; hb, bb = -40, mix(-60, 1420, q0); y0, y1 = mix(bb, b+40, k), mix(hb, b-h, k); A, B = [], []
    if y0 <= y1: return ''
    for j in range(30):
        v = j/29; f = .10+.95*max(0, S(math.pi*min(1, (.16+.84*v))**1.15))**.8*(1-v**6); d = 5*S(1.7*t+i)*v*v*k; la = mix(24, w*f*(1+.05*S(26*v+i)), k); y = mix(y0, y1, v)
        A.append((x-la+d, y)); B.append((x+la+d, y))
    return p(poly(A+B[::-1]), INK)+(tr(f'M{x+la*.0+w*.3:.0f} {mix(y0, y1, .3):.0f}L{x+w*.22+5*S(1.7*t+i)*.4:.0f} {mix(y0, y1, .66):.0f}', BF, 8, k) if k > .5 else '')


def crete(x, d=0): return 850+150*((x-560)/560)**2+8*S(x/90)+d
def dos(x, y, k, c, corps_=INK, chapeau=None, cheveux=None):
    """Tête et épaules, vues de loin."""
    q = p(poly(lissage([(-46, 150, 1), (-46, 40), (-24, 16), (24, 16), (46, 40), (46, 150, 1)], 6)), corps_)+el(0, -12, 24, 30, c)+p('M-9 8H9V30H-9Z', c)
    if chapeau: q += p('M-42 -22Q0 -12 42 -22L40 -30L26 -33L22 -62Q0 -72 -22 -62L-26 -33L-40 -30Z', INK)+p('M-26 -36Q0 -28 26 -36L25 -43Q0 -36 -25 -43Z', chapeau)
    return g(f'translate({x:.1f} {y:.1f}) scale({k})', q)


def plan4(t):
    j = rampe(7.75, 8.5, t); s = ''
    s += el(560, mix(1500, 470, douce(7.8, 8.75, t))-10*(t-8.7)*(t > 8.7), mix(300, 372, _f(8, 11, t)), mix(300, 372, _f(8, 11, t)), JA)
    x0 = 470+58*(t-8.3); up = mix(420, 0, j)
    q = ''
    def pers(dx, ph, ch): x = x0+dx; return dos(x, crete(x, -52)+5*S(7.4*t+ph), 1.55, INK, INK, ch)
    for dx in (290, 170): q += pers(dx, dx, JA)
    a = math.degrees(math.atan((crete(x0+290)-crete(x0+170))/120)); xc = x0+230; yc = crete(xc, -52)-92+3*S(7.4*t+1)
    q += g(f'translate({xc:.1f} {yc:.1f}) rotate({a:.1f}) scale(1.35)', p('M-128 -8L-112 -62H98L128 -34V-8Z', INK)+p('M-124 -12H124V-2H-124Z', JA)+tr('M-92 -36H86', JO, 5))
    for i, dx in enumerate((40, -66, -166, -262)): q += pers(dx, 1.7*i, (JA, None, BL, JA, None)[i] or PAP)
    x = x0-335-8*(t-8.3); q += dos(x, crete(x, -52)+5*S(6.6*t), 1.55, INK, BL)                                      # lui, sans chapeau, loin derrière
    P = [(x, crete(x)) for x in range(-40, 1140, 20)]
    sol = p(poly(P+[(1140, 1500), (-40, 1500)]), JO)+p(poly([(x, y+26+10*S(x/90)) for x, y in P]+[(1140, 1500), (-40, 1500)]), JA)
    for i in range(7): sol += tr('M'+'L'.join(f'{x} {crete(x)*.35+900*.65+70+i*62+i*i*4+8*S(x/140+i):.0f}' for x in range(-40, 1140, 60)), JF, 5+i)
    return s, g(f'translate(0 {up:.1f})', q+sol)


def plan34(t):
    k = rampe(7.95, 8.7, t)
    if t < 8.5:
        s = g('translate(540 640) scale(1) translate(-540 -640)', '')
        cam = vers(t, 4.10, 5.25, (1/K3, 80+540*K3, 356+640*K3), (1.0, 540, 640)) if t < 7.0 else vers(t, 7.10, 8.25, (1.0, 540, 640), (15.0, 880, 884))
        s = g(f'translate(540 640) scale({1+.022*max(0, t-4.9):.4f}) translate(-540 -640)', g(cam, livre(t)))
    else: s = fond(CR)
    if t < 7.7: return s+''.join(cypres(i, t, 0) for i in range(8))
    a, b = plan4(t); z = 1+.02*(t-8.4) if t > 8.4 else 1
    return g(f'translate(540 700) scale({z:.4f}) translate(-540 -700)', (fond(CR) if t >= 8.5 else s)+a+''.join(cypres(i, t, k) for i in range(8))+b)


# ------------------------------------------------------------ 5 et 6 : la salle blanche
def cercueil():
    q = p('M-470 0L-440 -150H440L470 0Z', INK)+p('M-452 -150L-420 -214H420L452 -150Z', INK)+p('M-440 -150H440V-138H-440Z', JO)+p('M-396 -196H396L402 -184H-402Z', '#4a4448')
    for x in (-280, 0, 280): q += tr(f'M{x-44} -92Q{x} -50 {x+44} -92', JA, 11)+el(x-44, -94, 9, 9, JA)+el(x+44, -94, 9, 9, JA)
    return q


VIS = [-380, -190, 0, 190, 380]
def vis(x, h=0, a=0): return p(f'M{x-6} {-214-h}V-206H{x+6}V{-214-h}Z', JF)+g(f'translate({x} {-218-h}) scale({.35+.65*abs(C(a)):.2f} 1)', p('M-19 -9Q0 -17 19 -9V4H-19Z', JA))


def salle(t):
    s = p('M-900 -400H2600V960H-900Z', PAP)+p('M-900 -400H2600V-20L700 960H-240L300 -400Z', CR)
    s += p('M120 70H420V400H120Z', BL)+''.join(tr(f'M{x} 70V400', CR, 14) for x in (220, 320))+tr('M120 235H420', CR, 14)+p('M100 400H440V424H100Z', SAB)
    s += p('M-900 960H2600V1700H-900Z', JO)+p('M-900 960H2600V976H-900Z', JF)
    for i in range(-5, 14): s += tr(f'M{i*230-100} 976L{i*330-300} 1700', JF, 6)
    # son ombre, à côté du cercueil, puis qui s'en va
    r = rampe(11.35, 12.75, t); s += g(f'translate({mix(330, -430, r):.1f} 960) scale({-1 if r < .10 else 1:.0f} 1)', g(f'rotate({-3*r+1.2*S(2*t):.2f})', homme(t=t, vide=BF, pas=None if r < .1 else 2.6*r*math.pi+.2, tete=6*(1-r))))
    for x in (440, 900): s += tr(f'M{x} 860L{x-52} 990M{x} 860L{x+52} 990', INK, 20)+tr(f'M{x-34} 940H{x+34}', INK, 10)
    s += p('M150 984Q660 1030 1190 984L1170 1012Q660 1050 180 1010Z', JF)
    tour = 9*max(0, t-11.85); h = 26*_f(11.85, 12.9, t); c = cercueil()+''.join(vis(x, h if x == 0 else 0, tour if x == 0 else 0) for x in VIS)
    s += g('translate(660 868)', c)
    e = sort(11.0, 11.8, t); rt = rampe(12.75, 13.35, t); x, y = 660+mix(420, 0, e)+1500*rt, 868-226-h-mix(330, 0, e)-1050*rt; an = 24*(1-e)
    out = p('M-6 -150H6V0H-6Z', '#6f6a63')+p('M-10 -2H10V6H-10Z', '#6f6a63')+p('M-20 -290Q0 -304 20 -290L16 -150H-16Z', JA)+tr('M-7 -280V-164M7 -280V-164', JF, 5)
    main_m = p(poly(lissage([(420, -520, 1), (170, -330), (60, -300), (6, -312), (-34, -280), (-36, -246), (-28, -214), (-20, -186), (6, -178), (42, -186), (96, -204), (240, -240), (520, -350, 1)], 8)), INK)
    main_m += ''.join(tr(f'M-30 {yy}Q-4 {yy+8} 24 {yy-4}', '#4a4448', 5) for yy in (-252, -226, -204))+p(poly([(150, -340), (196, -372), (300, -278), (252, -226)]), JA)+p(poly([(196, -372), (640, -700), (760, -480), (300, -278)]), INK)
    return s+g(f'translate({x:.1f} {y:.1f}) rotate({an+1.5*S(9*t)*(t > 11.85):.2f})', out+main_m)


def tasse(t, niveau=0):
    q = el(0, 6, 420, 62, JF)+el(0, -16, 400, 60, CR)+el(0, -22, 300, 40, SAB)
    return q


def bol(t):
    q = tr('M268 -330Q440 -340 420 -210Q404 -110 224 -112', CR, 44)+tr('M268 -330Q440 -340 420 -210Q404 -110 224 -112', SAB, 6)
    q += p('M-300 -400Q-290 -60 -120 -24H120Q290 -60 300 -400Z', CR)+p('M120 -400H300Q290 -60 120 -24H30Q150 -120 120 -400Z', SAB)
    q += p('M-297 -330Q0 -262 297 -330L290 -280Q0 -210 -290 -280Z', BL)+el(0, -400, 300, 54, CR)+el(0, -396, 274, 42, '#b98238')+p('M-250 -404Q-100 -372 60 -384Q-60 -350 -170 -366Q-238 -376 -250 -404Z', '#e0b777')
    return q


def cigarette(t, l=300, cendre=0):
    r = .5+.5*S(5*t); return p(f'M0 -15H{l*.3:.0f}V15H0Z', JO)+p(f'M{l*.3:.0f} -15H{l-26:.0f}V15H{l*.3:.0f}Z', CR)+p(f'M{l*.3:.0f} 5H{l-26:.0f}V15H{l*.3:.0f}Z', SAB)+p(f'M{l-26:.0f} -15H{l:.0f}V15H{l-26:.0f}Z', '#8d8578')+p(f'M{l-34:.0f} -15H{l-22:.0f}V15H{l-34:.0f}Z', teinte(JA, '#ffe08a', r))


def plan56(t):
    k = douce(12.62, 13.5, t); z = mix(1.02+.02*(t-11), .56, k)
    fx, fy = mix(540, 760, k), mix(640, 700, k)
    s = g(f'translate(540 {mix(640, 560, k):.1f}) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})', salle(t))
    if t > 12.6:
        x = mix(1700, 560, douce(12.62, 13.55, t)); lv = douce(14.12, 15.35, t)
        s += g(f'translate({x-560:.1f} 0)', p('M-1600 1090H1700V1500H-1600Z', BF)+p('M-1600 1090H1700V1108H-1600Z', BL)+p('M-1600 1240H1700V1500H-1600Z', BN))
        s += g(f'translate({x:.1f} 1150)', tasse(t)+g('translate(-392 -44) rotate(-9)', cigarette(t))+fumee(-104, -100, t, 420, CR if k < 0 else SAB, 1.5))
        s += g(f'translate({x+40*lv:.1f} {1128-900*lv**1.3:.1f}) rotate({-16*lv:.1f})', bol(t)+(''.join(fumee(a, -430, t+a, 250, CR, 1.5, .85) for a in (-110, 20, 130))))
    return s


# ------------------------------------------------------------ 7 : les mouchoirs, et la chaise sèche ; 8 et 9 : la mer
GO = [(120, 15.32), (320, 15.52), (520, 15.42), (720, 15.66), (520, 16.02), (120, 15.98), (320, 16.12)]
def chaise(c=INK):
    return p('M-66 -330H-50V0H-66Z', c)+p('M50 -330H66V0H50Z', c)+p('M-66 -330Q0 -362 66 -330V-296Q0 -326 -66 -296Z', c)+p('M-54 -262Q0 -284 54 -262V-240Q0 -262 -54 -240Z', c)+p('M-78 -152H78L88 -126H-88Z', c)+tr('M-58 -70H58', c, 9)


def mouchoir(t, i):
    b = 5*S(3*t+i); return p(poly(lissage([(-58, -346, 1), (0, -362), (58, -346, 1), (64+b, -250), (54, -196, 1), (22+b, -214), (4, -176, 1), (-22, -210), (-52+b, -186, 1), (-62, -260)], 6)), CR)+tr(f'M-26 -336Q-34 -280 {-24+b:.0f} -226M20 -340Q28 -290 {18+b:.0f} -230', SAB, 6)


def goutte(x, y, r, c=BL): return p(f'M{x} {y-2.1*r:.1f}C{x+.35*r:.1f} {y-1.1*r:.1f} {x+r:.1f} {y-.6*r:.1f} {x+r:.1f} {y:.1f}A{r:.1f} {r:.1f} 0 1 1 {x-r:.1f} {y:.1f}C{x-r:.1f} {y-.6*r:.1f} {x-.35*r:.1f} {y-1.1*r:.1f} {x} {y-2.1*r:.1f}Z', c)


def plan7(t):
    s = fond(PAP)+p('M-10 -10H1100V250L-10 900Z', CR)+p('M-10 900H1100V1400H-10Z', JO)+p('M-10 900H1100V914H-10Z', JF)
    q = ''
    for i, x in enumerate((120, 320, 520, 720, 940)):
        q += p(f'M{x-90} 1000H{x+90}L{x+150} 1046H{x-20}Z', JF)+g(f'translate({x} 1010) scale(1.12)', chaise()+(mouchoir(t, i) if i < 4 else ''))
        if i < 4:
            n = sum(max(0, min(1, (t-u-.30)*5)) for a, u in GO if a == x); q += el(x+6, 1074, 26*n**.5+10*n, (26*n**.5+10*n)*.30, BL) if n > 0 else ''
    q += g('translate(940 860)', el(0, -6, 46, 12, BF)+g('translate(-20 -20) rotate(-14) scale(.36)', cigarette(t)))+fumee(1016 if 0 else 1022, 818, t, 430, BF, 1.0)
    for x, u in GO:
        v = t-u
        if 0 < v < .30: q += goutte(x+6, 800+3000*v*v, 17)
    z = 1+.05*_f(15.3, 16.7, t); return g(f'translate(540 800) scale({z:.4f}) translate(-540 -800)', s+q)


def chem(n, t):
    if n == 0: f = _f(16.1, 19.55, t); return 500-330*(1-f)**2, 250+690*f
    f = _f(17.75, 19.55, t); return 584+420*(1-f)**2, 120+820*f


def nageur(n, t, k=1):
    x, y = chem(n, t); x2, y2 = chem(n, t-.05); a = math.degrees(math.atan2(-(x-x2), y-y2+1e-6)); q = ''; ph = 7.0*t+n*1.3
    q += p(poly(lissage([(-26, -34), (0, -26), (26, -34), (20, -96), (12, -150), (-12, -150), (-20, -96)], 6)), INK if n else INK, op=1)+(p('M-21 -104H21L18 -146H-18Z', JA if n else BL))
    for sg, d in ((-1, 0), (1, math.pi)):
        w = ph+d; hy, hx = 74*C(w)-26, sg*(34+30*abs(S(w))); air = S(w) > 0
        q += membre([(sg*22, -40), (sg*(44+10*abs(S(w))), (hy-40)/2), (hx, hy)], (11, 9, 7), INK if air else BF)
        if C(w) > .9: q += el(hx, hy+6, 20, 12, CR)
    q += ''.join(el(12*S(9*t+i*2), -168-16*i, 16-3*i, 9, CR) for i in range(3))
    q += el(0, 0, 25, 29, JA if n else '#1b2f52')+(tr('M-16 -8Q0 4 16 -8', JF, 5) if n else el(0, 14, 19, 14, INK))
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k})', q)


def sillage(n, t, sg):
    """Trace laissée par le nageur, qui s'écarte avec le temps."""
    P = []
    for i in range(40):
        u = i*.055; x, y = chem(n, t-u); x2, y2 = chem(n, t-u-.03); d = math.hypot(x-x2, y-y2)
        if d < .5: break
        nx, ny = -(y-y2)/d, (x-x2)/d; e = (16+66*u)*sg*-1; P.append((x+nx*e+3*S(9*u+3*t), y+ny*e))
    return P


def ruban(P, w0, w1, c, op=1):
    if len(P) < 3: return ''
    A, B = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i-1)], P[min(len(P)-1, i+1)]; d = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; w = mix(w0, w1, i/(len(P)-1))/2; A.append((x-(b[1]-a[1])/d*w, y+(b[0]-a[0])/d*w)); B.append((x+(b[1]-a[1])/d*w, y-(b[0]-a[0])/d*w))
    return p(poly(A+B[::-1]), c, op=op)


BORD, BORD_ = True, ''
def mer(t):
    s = fond(BL); r = random.Random(11)
    for i in range(46):
        x, y = r.uniform(-60, 1120), r.uniform(60, 1380); l = r.uniform(50, 120); d = 12*S(1.6*t+i); s += tr(f'M{x+d:.0f} {y:.0f}q{l/4:.0f} -13 {l/2:.0f} 0t{l/2:.0f} 0', BF if i % 3 else '#6f9fd8', 6)
    if not BORD: return s+BORD_
    b = 12*S(2*t); e = 1-.0
    s += p(f'M-20 -20H{640+b:.0f}C520 90 430 {150+b:.0f} 330 {176+b:.0f}S130 260 -20 {470+b:.0f}Z', CR)+p('M-20 -20H590C480 70 400 116 300 146S110 226 -20 410Z', JA)
    s += g('translate(150 90) rotate(-18)', p('M-62 -40L-30 -58H30L62 -40L48 -8L34 -14V56H-34V-14L-48 -8Z', BL)+p('M-16 -58L0 -40L16 -58Z', CR)+tr('M0 -38V54', BF, 4)+g('translate(98 20) rotate(24)', p('M-14 -34Q0 -44 14 -34V30Q0 40 -14 30Z', INK)+p('M22 -30Q36 -40 50 -30V34Q36 44 22 34Z', INK)))
    return s


def plan89(t):
    s = mer(t)
    for n in (0, 1):
        if n and t < 17.8: continue
        for sg in (-1, 1): s += ruban(sillage(n, t, sg), 16, 7, CR)
    return s+nageur(0, t)+(nageur(1, t) if t > 17.8 else '')


# ------------------------------------------------------------ 10 : le cinéma
FILM = marche.Marche(30, .27, 200, 60)
def chapeau(k=1): return p('M-74 0Q0 16 74 0Q66 -12 46 -14L40 -70Q0 -92 -40 -70L-46 -14Q-66 -12 -74 0Z', INK)+p('M-45 -16Q0 -4 45 -16L43 -34Q0 -22 -43 -34Z', JA)


def film(t, w, h):
    """Un petit homme court après son chapeau. Origine : coin de l'écran."""
    s = p(f'M0 0H{w}V{h}H0Z', CR); d = (t-19.4)*250
    for i in range(5): x = (i*260-d*.8) % 1300-200; s += p(f'M{x:.0f} {h-70}V{h-170-40*(i%3)}H{x+110:.0f}V{h-70}Z', SAB)
    s += p(f'M0 {h-72}H{w}V{h}H0Z', '#d3bd88')+tr(f'M0 {h-72}H{w}', INK, 6); x = 210+26*S(3*t)
    s += g(f'translate({x:.1f} {h-52}) scale(-.40 .40)', homme(t=t, allure=FILM.corps(t), vide=INK))
    u = (t*2.1) % 1; return s+g(f'translate({x+215+22*S(4*t):.1f} {h-66-190*u*(1-u)*2:.1f}) rotate({360*u*.5+20*S(5*t):.0f}) scale(.62)', chapeau())


def rang(t, y, k, n, dec, c, trou=()):
    q = ''
    for i in range(n):
        x = 540+(i-(n-1)/2+dec)*k*150
        if any(abs(x-a) < k*80 for a in trou): continue
        rire = abs(S(8.5*t+i*2.1+y))*13*k; ch = (i*7+int(y)) % 3 == 0
        q += dos(x+3*S(6*t+i), y-rire, k*1.55, c, c, BF if ch else None)
    return q


def plan10(t, k):
    """k : 0 = la mer, 1 = la salle."""
    cx, cy = 542, 940; R0, R1 = (150, 930), (110, 600)
    s = fond(teinte(BL, BN, k))
    if k < 1: s = g(f'translate(0 {-900*k:.0f})', mer(t))+fond(BN, k) if k > 0 else mer(t)
    ec = _f(.45, 1, k); w, h = 780, 490
    if ec > 0: s += p(f'M136 {355-259*ec:.0f}H944V{355+259*ec:.0f}H136Z', INK)+clip(f'M150 {355-245*ec:.0f}H930V{355+245*ec:.0f}H150Z', g('translate(150 110)', film(t, w, h)))
    L = lambda a, b, n: [(mix(a[0], b[0], i/(n-1)), mix(a[1], b[1], i/(n-1))) for i in range(n)]
    ed = []
    for n, sg, but in ((0, -1, (150, 600)), (1, 1, (930, 600))):
        P = sillage(n, 19.5, sg); P = P or [(500, 940)]*4; Q = L((500 if n == 0 else 584, 930), but, len(P)); ed.append([(mix(a[0], b[0], k), mix(a[1], b[1], k)) for a, b in zip(P, Q)])
    s += p(poly(ed[0]+ed[1][::-1]), '#ffe9b0', op=.34*k)+ruban(ed[0], mix(16, 9, k), mix(7, 12, k), mix_c(CR, '#ffe9b0', k))+ruban(ed[1], mix(16, 9, k), mix(7, 12, k), mix_c(CR, '#ffe9b0', k))
    m = 700*(1-sort(.35, 1, k)); s += g(f'translate(0 {m:.0f})', rang(t, 700, .62, 11, 0, '#142c50')+rang(t, 800, .84, 9, .5, '#102444'))
    ri = abs(S(8.5*t))*12*k
    for x, c, n in ((500, BL, 0), (584, JF, 1)):
        kk = mix(1, 1.62, k); X = mix(x, 452 if n == 0 else 628, k); s += p(poly([(X+a*kk, 940+b*kk-ri*n) for a, b in lissage([(-46, 200, 1), (-46, 46), (-20, 22), (20, 22), (46, 46), (46, 200, 1)], 6)]), c, op=k) if k > .02 else ''
        s += el(X, 940-ri*n, 25*kk, 29*kk, '#1b2f52' if n == 0 else JA)+(el(X, 940+14*(1-k), 19*(1-k), 14*(1-k), INK) if n == 0 and k < 1 else '')+(p(f'M{X-10*kk:.0f} {940+20*kk:.0f}h{20*kk:.0f}v{12*kk:.0f}h{-20*kk:.0f}Z', INK, op=k))
    if k < .22: s += nageur(0, t)+nageur(1, t)
    return s+g(f'translate(0 {m:.0f})', rang(t, 1160, 1.28, 7, .5, '#0a1830', (452, 628))+rang(t, 1310, 1.6, 6, .5, '#07111f'))


def mix_c(a, b, k): return teinte(a, b, k)


# ------------------------------------------------------------ 11 à 13 : le long du mur blanc
def femme(t, vide=None, tete=0, penche=0, allure=None, main=None):
    """Marie, debout, tournée vers la gauche : robe claire, chignon."""
    n, r, f = (vide,)*3 if vide else (INK, JA, JO); b = 8*S(1.8*t)
    q = ''.join(membre([(x, -230), (x+2, -120), (x-2, -30)], (19, 17, 11), n)+p(poly(lissage([(x+14, 0, 1), (x+14, -30), (x-14, -34), (x-52, -6), (x-50, 0, 1)], 5)), n) for x in (-14, 16))
    h_ = 0
    if allure:                                                  # elle marche : seules les jambes sous la robe se voient
        H_, JJ = allure[0], allure[1]; h_ = H_-346; q = ''.join(p(lisse([os2((G_[0], G_[1]-H_), 21, (A_[0], A_[1]-H_), 13), Polygon([(A_[0]-x*C(d_)-y*S(d_), A_[1]-H_-x*S(d_)+y*C(d_)) for x, y in ((-16, 34), (-18, 6), (14, -8), (30, 14), (58, 24), (60, 34))]).buffer(0)], 4), n) for G_, A_, d_ in JJ)
    o = bras((6, -528), (16, -330), n, n, ourlet=None)+L_([(-18, -590, 1), (-46, -540), (-52, -480), (-36, -412, 1), (-70, -300), (-88+b, -196, 1), (0, -184), (92+b, -200, 1), (66, -310), (38, -412, 1), (46, -490), (40, -556), (24, -590, 1)], r)
    if not vide: o += p('M-38 -420H40V-404H-40Z', INK)+L_([(24, -590, 1), (40, -556), (46, -490), (38, -412, 1), (66, -310), (92+b, -200, 1), (50, -190, 1), (30, -320), (14, -420), (22, -500)], f)
    h = L_([(4, -60), (-26, -54), (-41, -34), (-38, -8), (-53, 11, 1), (-42, 18), (-45, 29), (-40, 35), (-41, 48), (-24, 58), (-4, 50), (0, 66, 1), (0, 104, 1), (28, 104, 1), (28, 44), (46, 14), (50, -24), (32, -54)], n)+el(56, -30, 25, 27, n)
    if not vide: h += L_([(4, -62), (-28, -56), (-43, -34, 1), (-10, -36), (8, -14), (16, 26), (36, 36), (48, 12), (52, -24), (34, -56)], '#3a2a1c')+el(56, -30, 25, 27, '#3a2a1c')+tr('M34 -44Q40 -28 36 -12', JA, 9)
    o += g(f'rotate({tete:.2f} 8 -580)', g('translate(0 -640)', h))+bras((0, -528), main or (-10, -330), r, n, ourlet=None if vide else f)
    return q+g(f'translate(0 {-h_:.1f}) rotate({penche:.2f} 0 -300)', o)


MX, FX2, SOL12 = 570, 685, 905                              # lui, elle, le quai
DEP = marche.Depart(24.30, .50, 184, 24)
XV = -38                                                      # vitrine : milieu du costume, dans le monde du mur
def xm(t): return MX-.34*DEP.bassin(t)


def vitrine(t):
    x0, x1, y0, y1 = XV-300, XV+130, 470, 912; s = p(f'M{x0-24} {y0-74}H{x1+24}V{SOL12}H{x0-24}Z', BF)+p(f'M{x0} {y0}H{x1}V{y1-40}H{x0}Z', JA)+p(f'M{x0} {y1-70}H{x1}V{y1-40}H{x0}Z', JF)
    s += p(f'M{x0-24} {y0-20}H{x1+24}L{x1+44} {y0+26}H{x0-44}Z', BL)+''.join(p(f'M{x0-24+i*95:.0f} {y0-20}h48l4 46h-52Z', CR) for i in range(5))
    s += f'<text x="{(x0+x1)/2:.0f}" y="{y0-34}" text-anchor="middle" font-family="Liberation Serif, Georgia, serif" font-style="italic" font-size="34" fill="{CR}">Mariage</text>'
    k = .51; q = L_([(-24, -604, 1), (-58, -560), (-66, -480), (-54, -400), (-62, -300, 1), (62, -300, 1), (54, -400), (66, -500), (50, -570), (22, -606, 1)], INK)+p('M-36 -300H36V-60H4V-250H-4V-60H-36Z', INK)+p('M-22 -604L4 -470L22 -606Z', CR)+p('M-16 -596H16V-578H-16Z', INK)+el(-40, -520, 9, 9, CR)
    s += g(f'translate({XV} {y1-66}) scale({k})', q+tr('M0 -60V0M-40 0H40', INK, 10))
    r = L_([(-18, -586, 1), (-46, -540), (-34, -430, 1), (-90, -240), (-130, -40, 1), (0, -20), (140, -40, 1), (96, -240), (36, -430, 1), (44, -540), (18, -586, 1)], CR)+tr('M-20 -400Q-44 -220 -60 -50M20 -400Q44 -220 66 -50M0 -400V-40', SAB, 7)+tr('M-34 -430H36', BL, 9)
    return s+g(f'translate({XV-190} {y1-62}) scale({k*.94})', r)+tr(f'M{(x0+x1)/2+20:.0f} {y0}V{y1-40}', BF, 8)+tr(f'M{x0+30} {y0+70}L{x0+100} {y0+40}M{x0+30} {y0+110}L{x0+150} {y0+58}', '#ffd978', 8)


def quai(t):
    s = p('M-2600 -700H2400V500H-2600Z', BL)+el(230, 246, 0, 0, JA)
    for d in (-1900, -1260, -620, 20, 660): s += g(f'translate({d} -190)', alger())
    s += p('M-2600 300H2400V910H-2600Z', PAP)+p('M-2600 288H2400V316H-2600Z', CR)+p('M-2600 316H2400V328H-2600Z', SAB)+p('M-2600 868H2400V910H-2600Z', SAB)
    s += p(f'M-2600 {SOL12-2}H2400V1900H-2600Z', JA)+p(f'M-2600 {SOL12-2}H2400V{SOL12+8}H-2600Z', JO)
    for i in range(-14, 14): s += tr(f'M{i*170} 1010h{70+13*(i%3)}M{i*190+80} 1130h{100}M{i*230} 1260h140', JO, 7)
    for x in (-1130, 960, -130):                                     # un palmier, ombre comprise
        s += p(f'M{x-10} {SOL12+30}Q{x+4} 600 {x-22} 330L{x+6} 330Q{x+30} 600 {x+22} {SOL12+30}Z', INK) if x != -130 else ''
        if x != -130:
            for a in (-160, -128, -95, -62, -30, 4, 176): w = math.radians(a+3*S(1.4*t+a)); q = [(x-8, 332), (x-8+110*C(w), 332+90*S(w)-26), (x-8+210*C(w), 332+130*S(w)+60)]; s += p(f'M{q[0][0]} {q[0][1]}Q{q[1][0]:.0f} {q[1][1]-20:.0f} {q[2][0]:.0f} {q[2][1]:.0f}Q{q[1][0]:.0f} {q[1][1]+34:.0f} {q[0][0]} {q[0][1]+12}Z', INK)
    return s+tr('M-40 520l36 14l-8 30M760 470l40 18M-900 560l44 -14M1200 640l50 14', SAB, 6)


OX, OK = -300, 1.42                                           # décalage et taille des ombres sur le mur
def ombres_mur(t):
    pc = 7*rampe(21.0, 21.75, t)*(1-rampe(24.1, 24.7, t))+1.2*S(2*t); rap = 58*rampe(21.05, 22.0, t)+34*rampe(22.7, 23.8, t); dem = rampe(24.05, 24.45, t)
    sens = -1 if dem < .5 else 1; x = xm(t); a = homme(t=t, allure=DEP.corps(t), vide=BF) if t > 24.45 else homme(t=t, vide=BF, tete=3*S(1.5*t))
    lar = abs(1-2*dem)*.5+.5; f = g(f'translate({FX2+OX+60-rap:.1f} {SOL12-24}) scale({.34*OK})', femme(t, JF, -4*rampe(21, 21.7, t), -pc))
    return f+g(f'translate({x+OX:.1f} {SOL12-24}) scale({sens*lar*.34*OK:.4f} {.34*OK})', a), sens*lar


def mur(t):
    o, sx = ombres_mur(t); vit_ = vitrine(t)
    x = xm(t); a = homme(t=t, allure=DEP.corps(t)) if t > 24.45 else homme(t=t, tete=3*S(1.5*t))
    v = quai(t)+vit_+(clip(f'M{XV-300} 470H{XV+130}V872H{XV-300}Z', store(XV-300, 470, XV+130, 872, 402*sort(27.85, 28.45, t))) if t > 27.85 else '')+o+el(x, SOL12+16, 46, 7, JF)+el(FX2, SOL12+16, 40, 7, JF)+g(f'translate({FX2} {SOL12+16}) scale(.32)', femme(t, None, -3+2*S(1.3*t)))+g(f'translate({x:.1f} {SOL12+16}) scale({sx*.34:.4f} .34)', a)
    return v


def store(x0, y0, x1, y1, h, c1=JA, c2=JO):
    """Un store qui descend : h = hauteur déroulée."""
    q = p(f'M{x0} {y0}H{x1}V{y0+h:.1f}H{x0}Z', c1); n = int(h//26)
    return q+''.join(p(f'M{x0} {y0+h-26*i-9:.1f}H{x1}V{y0+h-26*i:.1f}H{x0}Z', c2) for i in range(n+1) if y0+h-26*i-9 > y0)+p(f'M{x0} {y0+h-8:.1f}H{x1}V{y0+h+4:.1f}H{x0}Z', JF)


SX, SY = 330, 610                                            # centre des ombres au plan 11
def plan1113(t):
    if t < 22.35: cam = f'translate(540 640) scale({3.0*(1+.02*(t-21)):.4f}) translate({-SX} {-SY})'
    elif t < 24.9: cam = vers(t, 22.35, 23.75, (3.08, SX, SY), (1.0, 460, 640))
    else:
        x = xm(t); f = douce(24.9, 26.7, t); cam = f'translate(540 640) scale({mix(1, 1.42, douce(25.4, 26.9, t)):.4f}) translate({-mix(460, x-150, f):.1f} {-mix(640, 700, douce(25.4, 26.9, t)):.1f})'
    if t > 28.0:
        k = douce(28.0, 28.62, t); x = xm(t); z0 = 1.42; cam = f'translate(540 640) scale({zoom(1.42, 4.6, k):.4f}) translate({-mix(x-150, XV-197, k):.1f} {-mix(700, 690, k):.1f})'
    s = mur(t)
    return g(f'translate(540 640) scale({1+.022*max(0, min(t, 28)-23.5):.4f}) translate(-540 -640)', g(cam, s))


# ------------------------------------------------------------ 14 : la fenêtre d'en face
FE = (560, 330, 860, 760)                                    # la fenêtre éclairée
def facade(t):
    s = fond(BN)+p('M-600 -400H1700V1800H-600Z', '#0f2747')
    for y in (-190, 330, 850, 1370):
        s += p(f'M-600 {y+500}H1700V{y+516}H-600Z', '#1b3d6b')
        for x in (-400, 80, 560, 1040):
            if (x, y) == (560, 330): continue
            s += p(f'M{x-14} {y-14}H{x+314}V{y+444}H{x-14}Z', '#1b3d6b')+p(f'M{x} {y}H{x+300}V{y+430}H{x}Z', '#081528')+p(f'M{x} {y}H{x+142}V{y+430}H{x}ZM{x+158} {y}H{x+300}V{y+430}H{x+158}Z', '#143258' if (x+y) % 7 else '#081528')
            if (x+y) % 7: s += ''.join(tr(f'M{x+a} {y+b}h112', '#0b1f3b', 6) for a in (14, 172) for b in range(30, 420, 34))
    return s


COUPS = [30.98, 31.30]
def brasleve(t):
    k = rampe(30.45, 30.80, t)
    for u in COUPS: k = k-rampe(u-.10, u, t)+rampe(u+.05, u+.22, t)*(u != COUPS[-1])
    return max(0, k)


def rideau(x0, y0, x1, y1, t, c1=JA, c2=JO):
    """Un rideau tiré : des plis verticaux qui ondulent à peine."""
    q = p(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', c1); n = 9
    for i in range(n):
        x = x0+(x1-x0)*(i+.5)/n; d = 3.5*S(1.3*t+i*1.4); q += p(f'M{x-3} {y0}Q{x+7+d:.1f} {(y0+y1)/2} {x-4-d:.1f} {y1}H{x+8+d:.1f}Q{x+15+d:.1f} {(y0+y1)/2} {x+4} {y0}Z', c2)
    return q


def plan14(t, dedans=None, h=None, cam=None, tissu=None):
    """dedans : ce qu'on voit par la fenêtre avant que le store tombe ; h : hauteur du store."""
    x0, y0, x1, y1 = FE; k = brasleve(t); ch = sum(amorti(t-u, 1, 6, 30) for u in COUPS)
    s = facade(t)+p(f'M{x0-20} {y0-20}H{x1+20}V{y1+20}H{x0-20}Z', BL)
    lum = teinte(JA, '#ffd15a', .5+.5*ch if ch > -.9 else 0); h = y1-y0 if h is None else h; fond_ = (dedans or '')+(store(x0, y0, x1, y1, h, lum) if h > 1 else ''); q = ''
    xh = x0+mix(170, 196, rampe(28.7, 29.7, t))+12*S(1.6*(t-28.6))
    m = (mix(-60, -20, k), mix(-300, -800, k)); hm = homme(t=t, pas=None, vide=INK, mav=(mix(-70, 60, k), mix(-330, -790, k)), penche=-5*(1-k)*(t > 30.4), pli_av=1 if k > .3 else -1)
    q += g(f'translate({xh:.1f} {y1+250}) scale(.80)', hm)
    dw = 70*rampe(30.8, 31.4, t); q += g(f'translate({x0+30-10*rampe(30.6, 31.0, t):.1f} {y1+275+dw:.1f}) scale(-.72 .72)', femme(t, INK, 0, 12*rampe(30.5, 31.3, t)))
    lx = x0+84+26*ch; q += tr(f'M{x0+84} {y0}L{lx:.0f} {y0+64}', INK, 7)+p(f'M{lx-34:.0f} {y0+96}L{lx-16:.0f} {y0+62}H{lx+16:.0f}L{lx+34:.0f} {y0+96}Z', INK)
    if tissu: fond_ = rideau(x0, y0, x1, y1, t, *tissu[:2]); q = g('translate(0 0)', q, tissu[2])
    s += clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', fond_)+(clip(f'M{x0} {y0}H{x1}V{y0+h:.1f}H{x0}Z', q) if h > 1 else '')+p(f'M{x0-30} {y1+16}H{x1+30}V{y1+38}H{x0-30}Z', BL)
    # lui, au balcon d'à côté, qui fume
    bx, by = 80, 850; s += p(f'M{bx} {by}H{bx+300}V{by+430}H{bx}Z', '#081528')
    mm = (-92+10*S(1.1*t), mix(-470, -560, rampe(30.0, 30.4, t)*(1-rampe(31.4, 31.8, t)))); s += g(f'translate({bx+140} {by+610}) scale(-.72 .72)', homme(t=t, mav=mm, tete=-6))
    fx, fy = bx+140+.72*108, by+610+.72*(mm[1]-6); s += g(f'translate({fx:.1f} {fy:.1f}) rotate(-12) scale(.20)', cigarette(t))+fumee(fx+58, fy-16, t, 300, '#8fb0dc', .9)
    s += p(f'M{bx-46} {by+330}H{bx+346}V{by+350}H{bx-46}Z', BL)+''.join(tr(f'M{x} {by+344}V{by+500}', BL, 8) for x in range(bx-36, bx+346, 34))+p(f'M{bx-46} {by+494}H{bx+346}V{by+516}H{bx-46}Z', BL)
    kz = douce(28.62, 29.35, t); cam = cam or f'translate(540 640) scale({zoom(4.4, 1.0, kz)*(1+.03*_f(29.3, 32, t)):.4f}) translate({-mix(710, 540, kz):.1f} {-mix(545, 700, kz):.1f})'
    return g(cam, s)


def dessin(t):
    if t < 2.0: return plan1(t)
    if t < 4.10: return plan2(t)
    if t < 11.0: return plan34(t)
    if t < 15.3: return plan56(t)
    if t < 16.32: return plan7(t)
    if t < 16.95: r = zoom(20, 1500, _f(16.32, 16.95, t)); return plan7(t)+clip(f'M{326-r:.1f} {1074:.1f}a{r:.1f} {mix(.3, 1, _f(16.32, 16.7, t))*r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {mix(.3, 1, _f(16.32, 16.7, t))*r:.1f} 0 1 0 {-2*r:.1f} 0Z', plan89(t))
    if t < 19.46: return plan89(t)
    if t < 20.72: return plan10(t, rampe(19.46, 20.0, t))
    if t < 21.12:                                              # l'écran devient le mur
        k = douce(20.72, 21.12, t); a, b, c, d = mix(150, -20, k), mix(110, -20, k), mix(930, 1100, k), mix(600, 1400, k)
        return g(f'translate(0 {500*k:.0f})', '')+plan10(t, 1)+clip(f'M{a} {b}H{c}V{d}H{a}Z', plan1113(t))
    if t < 28.62: return plan1113(t)
    return plan14(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else: rendre(dessin, OUT, 0, 32.02)
