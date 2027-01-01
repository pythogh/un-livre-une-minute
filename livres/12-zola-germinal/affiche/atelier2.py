"""Atelier de style, tour 2 (1er janvier 2027) : « inspire-toi de La Métamorphose, pour le style dynamique et le dessin ».
Du livre 1 on prend la façon de faire : deux couleurs franches, crème et noir, objets cernés vus de près, profils avec un visage, lumière en diagonale, une chose qui en devient une autre. Pas ses couleurs ni ses images.

    python3 livres/12-zola-germinal/affiche/atelier2.py [1a 1b …]   → out/germinal-atelier-2/"""
import math, random, sys
from pathlib import Path
sys.path[:0] = ['outils', 'livres/01-kafka-la-metamorphose/affiche']
from affiche import clip, el, fil, g, image, lissage, mix, p, poly, rond, tr
import lot1 as K
from corps import pli
from PIL import Image, ImageDraw, ImageFont

J, JF, JN, JC = '#ffbd1c', '#d5860f', '#8a4f0c', '#ffdc7e'
B, BF, BN, BC = '#1d72b8', '#12486f', '#0c2a42', '#8fc0df'
PAP, SAB, INK, CAR = '#f6e8cb', '#e6d0a4', '#241e21', '#43343a'
VERT = '#3d9a55'
C, S = math.cos, math.sin
L = K.L_; membre = K.membre; plein = lambda c: p('M-20 -20H1100V1380H-20Z', c)
T = lambda d, w=10, c=INK: tr(d, c, w)
cerne = lambda P, c, w=11, n=8, t=INK: p(poly(lissage(P, n)), c, t, w)


# ------------------------------------------------------------ les motifs
def briques(x0, x1, y0, y1, c, l=132, h=58, seed=1, plein_=.0, c2=None):
    r = random.Random(seed); q = ''; j = 0
    for y in range(y0, y1, h):
        q += tr(f'M{x0} {y}H{x1}', c, 4)
        for x in range(x0-(l//2 if j % 2 else 0), x1, l):
            q += tr(f'M{x} {y}V{y+h}', c, 4)
            if r.random() < plein_: q += p(f'M{x+6} {y+6}H{x+l-6}V{y+h-6}H{x+6}Z', c2 or c)
        j += 1
    return q


def charbon(x0, x1, y0, y1, c, seed=1, k=1., pas=118):
    """Le motif de la mine, comme un papier peint : des éclats de charbon à trois facettes."""
    r = random.Random(seed); q = ''; j = 0
    for y in range(y0, y1, pas):
        for x in range(x0+(pas//2 if j % 2 else 0), x1, pas):
            a = r.uniform(-25, 25); q += g(f'translate({x} {y}) rotate({a:.0f}) scale({k})', p('M-30 6L-14 -24L6 -20L0 4Z', c)+p('M12 -18L32 -4L26 16L6 8Z', c)+p('M-26 14L-2 12L20 20L4 30L-16 28Z', c))
        j += 1
    return q


def touffes(x0, x1, y0, y1, n, c, seed=1):
    r = random.Random(seed); return ''.join(g(f'translate({r.uniform(x0, x1):.0f} {r.uniform(y0, y1):.0f}) scale({r.uniform(.7, 1.2):.2f})', tr('M0 0L-20 -26M0 0L-3 -40M0 0L16 -30', c, 6)) for _ in range(n))


def planches(y0, c, trait, vx=540, y1=1380, n=15):
    return p(f'M-20 {y0}H1100V{y1}H-20Z', c)+''.join(fil([(vx+(i-n/2)*110, y0), (vx+(i-n/2)*330, y1)], trait, 5) for i in range(n+1))+tr(f'M-20 {y0}H1100', INK, 9)


def rayons(cx, cy, c1, c2, fl=None, n=22, a0=.1):
    s = plein(c1)
    for i in range(n):
        a = a0+2*math.pi*i/n; w = math.pi/n*(.92+.16*S(3*i)); s += p(poly([(cx, cy), (cx+2200*C(a), cy+2200*S(a)), (cx+2200*C(a+w), cy+2200*S(a+w))]), c2)
        if fl: b = a+w*1.5; r0 = 470+120*S(5*i); s += tr(f'M{cx+r0*C(b):.0f} {cy+r0*S(b):.0f}L{cx+2200*C(b):.0f} {cy+2200*S(b):.0f}', fl, 12)
    return s


# ------------------------------------------------------------ les gens, de profil, vers la gauche ; origine au sol, environ 800 de haut
TETE = [(-20, -240, 1), (-44, -262), (-46, -304), (-14, -330), (22, -318), (32, -286, 1), (50, -266, 1), (34, -260, 1), (58, -240), (30, -236), (24, -214), (6, -196, 1), (-24, -196, 1)]
def jambes(pas, c):
    a_, b_, rb = K.jambes(pas); return (a_+b_ if c == INK else (a_+b_).replace(INK, c).replace('#8a6a55', c)), rb
def homme(pas=None, coiffe='casquette', lis=J, foulard=J, patron=False, c=INK, vent=1, pen=0, boutons=True):
    plat = c != INK                                          # une ombre : une seule couleur
    if pas is None: q = membre([(30, -420), (52, -222), (64, -46)], (58, 44, 33), c)+g('translate(70 0)', K.soulier(0, 0, -1))+membre([(-24, -420), (-44, -230), (-50, -46)], (58, 46, 34), c)+g('translate(-42 0)', K.soulier(0, 0, -1)); rb = 0
    else: q, rb = jambes(pas, c)
    if plat: q = q.replace(INK, c).replace('#8a6a55', c)
    if patron: t = L([(34, -762, 1), (96, -722), (128, -600), (122, -470), (150, -250, 1), (0, -236), (-120, -256, 1), (-158, -420), (-166, -540), (-112, -690), (-50, -752, 1)], c)
    else: t = L([(34, -762, 1), (92, -726), (118, -610), (108, -490), (116, -376, 1), (4, -364), (-104, -380, 1), (-112, -470), (-116, -580), (-94, -692), (-50, -752, 1)], c)
    if not plat:
        if lis: t += tr('M102 -690Q126 -600 100 -484L106 -396', lis, 7)
        if boutons: t += ''.join(el(-92-(26 if patron else 4)*S(1.1*i), -640+76*i, 9, 9, lis or J) for i in range(4 if patron else 3))
    h = L(TETE, c)
    if coiffe == 'casquette': h += L([(-50, -284, 1), (-62, -316), (-40, -346), (10, -352), (42, -326), (48, -306, 1), (78, -292, 1), (72, -282, 1), (36, -292), (-6, -286)], c)+('' if plat else tr('M-44 -292Q0 -300 44 -304', lis or CAR, 7))
    elif coiffe == 'haut': h += g('translate(-4 -322) rotate(-3) scale(.30 .40)', L([(-250, -6), (-190, 10, 1), (-164, -10, 1), (-176, -300), (-182, -338, 1), (0, -352), (182, -338, 1), (176, -300), (164, -10, 1), (190, 10, 1), (250, -6), (214, 44), (0, 66), (-214, 44)], c)+('' if plat else p('M-166 -78Q0 -56 166 -78L165 -8Q0 18 -165 -8Z', lis or J)))
    elif coiffe == 'cheveux': h += L([(-46, -300), (-50, -330), (-18, -352), (20, -344), (42, -318), (24, -306), (-20, -300)], c)
    t += g('translate(-8 -478) scale(-1.36 1.36)', h)
    if patron and not plat: t += p('M-48 -762L44 -752L46 -728L-54 -740Z', PAP)
    if foulard:
        f = c if plat else foulard
        t += L([(40, -760), (104, -776), (168, -742), (232, -774), (286, -744, 1), (278, -706, 1), (228, -734), (168, -700), (100, -734), (44, -722)], f) if vent else ''
        t += L([(-54, -768), (0, -754), (52, -764), (58, -726), (4, -712), (-62, -732)], f)+('' if plat else tr('M-44 -746Q4 -732 48 -744M66 -750Q116 -758 164 -726', JF if f == J else CAR, 6))
    ep, po = (14, -688), (-46, -446); co = pli(ep, po, 160, 146, -1)
    t += membre([ep, co, po], (54, 44, 32), c)+('' if plat else tr(f'M{ep[0]-28} {ep[1]+60}Q{co[0]-38:.0f} {co[1]:.0f} {po[0]-6} {po[1]-26}M{po[0]-40} {po[1]+22}L{po[0]+44} {po[1]+34}', CAR, 6))
    return q+g(f'translate(0 {-rb:.1f}) rotate({pen} 0 -400)', t)
def pose(x, y, h, sens=1, **k):
    """sens 1 : il regarde à droite."""
    e = h/800; return g(f'translate({x} {y}) scale({-sens*e:.4f} {e:.4f})', homme(**k))


def catherine(pas=.6, c=INK):
    """Elle pousse, penchée, vers la droite ; bonnet clair, toujours couverte. Environ 330 de haut."""
    q = membre([(-6, -168), (-4-70*S(pas), -92), (-70-60*S(pas), -20)], (34, 24, 15), c)+membre([(6, -168), (66, -104), (40, -18)], (36, 25, 15), c)
    q += g('translate(-136 0) scale(.42)', K.soulier(0, 0, 1, 24))+g('translate(28 0) scale(.42)', K.soulier(0, 0, 1))
    q += L([(-44, -160, 1), (-40, -206), (20, -262), (84, -296), (122, -286), (126, -246), (84, -200), (40, -150), (0, -138)], c)+tr('M-30 -204Q24 -262 80 -284', J, 6)
    q += membre([(100, -262), (150, -216), (206, -214)], (22, 17, 12), c)
    q += g('translate(146 -62) rotate(14) scale(.84)', L(TETE, c)+L([(-52, -232, 1), (-60, -286), (-34, -336), (12, -344), (36, -318), (24, -300, 1), (-8, -286), (-16, -250), (-14, -226, 1)], PAP)+tr('M-12 -230Q-18 -284 22 -302', SAB, 6))
    return q


def chariot(charge=1):
    """La berline : des planches, du fer, deux roues. Origine : le rail, au milieu."""
    q = L([(-120, -150, 1), (-92, -192), (-58, -182), (-34, -214), (8, -196), (38, -218), (72, -190), (96, -184), (122, -150, 1)], INK)+tr('M-58 -182L-40 -164M8 -196L-4 -170L22 -162M72 -190L58 -166', CAR, 6) if charge else ''
    q += p('M-140 -152H140L112 -36H-112Z', J, INK, 11)+tr('M-130 -114H130M-120 -76H120', JF, 6)+tr('M-64 -150L-54 -38M64 -150L54 -38', INK, 9)
    return q+''.join(el(x, -22, 24, 24, INK)+el(x, -22, 9, 9, J) for x in (-70, 70))


# ------------------------------------------------------------ 1 : l'ombre d'un homme devient une foule
def im1(k):
    """« Il cherchait juste du travail. / Il va mener une grève. »"""
    s = plein(J)+briques(-60, 1100, 20, 1092, '#eda511', plein_=.10)+p('M-20 -20H1100V330L-20 700Z', JF, op=.55)
    f = lambda q: g('translate(150 -34)', q); o = '#9c5a0a'; r = random.Random(4); q = ''
    if k == 0: q = g('translate(770 1100) scale(-1.16 1.16)', homme(pas=.5, c=o))
    else:
        for rang, (n, x0, dx, h0, co) in enumerate(((8, 420, 104, 850, '#bd7512'), (7, 470, 118, 640, o))):
            for i in range(n):
                x = x0+i*dx; h = h0+70*S(i*2.3+rang); u = ''
                u += g(f'translate({x} 1110) scale({-h/800:.3f} {h/800:.3f})', homme(coiffe=('casquette', 'cheveux')[(i+rang) % 2], c=co, foulard=None))
                if (i+rang) % 2 == 0:                        # le bras levé : un poing, une pioche
                    a = math.radians(-70+r.uniform(-16, 12)); ep = (x+10, 1110-h*.83); R_ = h*.40; m = (ep[0]+R_*C(a), ep[1]+R_*S(a)); e = h/800; u += membre([ep, pli(ep, m, R_*.54, R_*.54, 1), m], (44*e, 36*e, 26*e), co)+el(round(m[0]), round(m[1]), 32*e, 30*e, co)
                    if i % 4 == rang: u += g(f'translate({m[0]:.0f} {m[1]:.0f}) rotate({r.uniform(4, 22):.0f}) scale({e*.9:.2f})', p('M-11 90V-170H11V90Z', co)+L([(-150, -118, 1), (-70, -176), (0, -190), (70, -176), (150, -118, 1), (64, -146), (0, -152), (-64, -146)], co))
                q += u
    s += clip('M-20 -20H1100V1092H-20Z', q)+planches(1092, BF, BN, 300)+p('M-20 1062H1100V1092H-20Z', INK)
    s += p(poly([(150, 1176), (420, 1176), (1100, 1110), (1100, 1096), (560, 1096)]), BN)
    return s+pose(300, 1206, 830, pas=.5)


# ------------------------------------------------------------ 2 : la mine devient une bête
def im2(k):
    """« Une mine l'embauche. » Chez Zola, le Voreux est une bête tapie qui avale les hommes."""
    s = plein(B)+p('M-20 -20H1100V150L-20 620Z', BF)
    for x, y, a in ((250, 230, 1), (846, 190, -1)):          # les cheminées : des cornes
        d = 60*k*a; s += L([(x-46, 620, 1), (x-34-d*.3, 420), (x-28-d*1.6, y, 1), (x+28-d*1.6, y-6*k, 1), (x+34-d*.3, 420), (x+46, 620, 1)], INK)+tr(f'M{x-30-d*1.3:.0f} {y+44}L{x+30-d*1.3:.0f} {y+44}', J, 9)
        s += L([(x-26-d*1.6, y-8, 1), (x-50-d, y-90), (x+20, y-150), (x+30, y-240), (x+190, y-330, 1), (x+150, y-190), (x+110, y-90), (x+30-d*1.6, y-8, 1)], INK)
    for a, b in (((-96, 560), (-44, 250)), ((96, 560), (44, 250)), ((-96, 560), (32, 400)), ((96, 560), (-32, 400)), ((-58, 340), (40, 250)), ((58, 340), (-40, 250))): s += fil([(540+a[0], a[1]), (540+b[0], b[1])], INK, 15)
    s += p(rond(540, 200, 92), BN if not k else JF, INK, 17)+''.join(tr(f'M540 200L{540+92*C(i*math.pi/4):.0f} {200+92*S(i*math.pi/4):.0f}', INK, 9) for i in range(8))+el(540, 200, 20, 20, J)+p('M470 284H610V306H470Z', INK)
    s += p('M-20 980H1100V1380H-20Z', PAP)+touffes(0, 1080, 1040, 1360, 26, SAB, 3)
    d = 46*k                                                 # le corps de la fosse ; il se ramasse
    s += cerne([(70-d, 1010, 1), (96-d, 640+d, 1), (300, 500+d*.4, 1), (540, 590-d*.6, 1), (780, 500+d*.4, 1), (984+d, 640+d, 1), (1010+d, 1010, 1)], INK, 10)
    s += clip(poly([(76-d, 1006), (104-d, 646+d), (300, 510+d*.4), (540, 600-d*.6), (780, 510+d*.4), (976+d, 646+d), (1004+d, 1006)]), briques(20, 1080, 520, 1010, CAR, 104, 48, 2))
    s += tr(f'M{84-d} {634+d}L300 {494+d*.4:.0f}L540 {584-d*.6:.0f}L780 {494+d*.4:.0f}L{996+d} {634+d}', PAP, 26)
    for sg in (-1, 1):                                       # les fenêtres : des yeux
        X = 540+sg*236
        if k == 0: s += p(f'M{X-74} 650H{X+74}V780H{X-74}Z', J, INK, 12)+tr(f'M{X} 650V780M{X-74} 715H{X+74}', INK, 11)+p(f'M{X-74} 656L{X+70} 656L{X-74} 740Z', JC, op=.8)
        else: s += cerne([(X-sg*112, 716, 1), (X-sg*60, 790), (X+sg*40, 786), (X+sg*116, 640, 1), (X+sg*20, 664)], J, 14)+el(X-sg*8, 726, 20, 46, INK)+tr(f'M{X-sg*132} 690L{X+sg*124} 606', INK, 26)
    for i in range(7): s += el(120+i*140, 966, 9, 9, J) if k == 0 and i not in (2, 3, 4) else ''
    if k == 0: arc = 'M440 1014V880Q440 800 540 800Q640 800 640 880V1014Z'; s += p(arc, BN, INK, 12)+clip(arc, p('M440 1014V960L540 900L640 960V1014Z', JF))+tr('M440 1014V880Q440 800 540 800Q640 800 640 880V1014', J, 12)
    else:
        arc = poly(lissage([(210, 1016, 1), (236, 900), (360, 838), (540, 826), (720, 838), (844, 900), (870, 1016, 1)], 10)); s += p(arc, '#0a0d12', INK, 12)+clip(arc, L([(330, 1020, 1), (420, 930), (540, 914), (660, 930), (750, 1020, 1)], JN))
        s += ''.join(p(poly([(x-34, 826+abs(x-540)**2/1600), (x+34, 826+abs(x-540)**2/1600), (x+3*S(x), 912+abs(x-540)**2/1500)]), PAP, INK, 7) for x in range(300, 800, 80))+tr(poly(lissage([(210, 1016, 1), (236, 900), (360, 838), (540, 826), (720, 838), (844, 900), (870, 1016, 1)], 10))[:-1], J, 12)
    w = mix(62, 150, k)                                      # les rails : la langue
    lg = [(540-w, 1012, 1), (540-w*1.25, 1130), (540-w*1.9, 1390, 1), (540+w*1.9, 1390, 1), (540+w*1.25, 1130), (540+w, 1012, 1)]; s += L(lg, JF if k else SAB)+(tr(f'M540 1016V1380', JN, 8) if k else '')
    for i in range(6): u = (i+.4)/6; y = 1016+370*u**1.3; s += fil([(540-w*(.9+.9*u), y), (540+w*(.9+.9*u), y)], INK, 8+10*u)
    for sg in (-1, 1): s += p(poly([(540+sg*w*.6-5, 1012), (540+sg*w*.6+5, 1012), (540+sg*w*1.3+11, 1390), (540+sg*w*1.3-11, 1390)]), INK)
    if k: s += ''.join(pose(x, y, h, sg, pas=ph, foulard=J if i == 3 else None, lis=None, boutons=False, vent=0) for i, (x, y, h, sg, ph) in enumerate(((470, 1056, 92, 1, .5), (596, 1092, 116, -1, 1.1), (452, 1164, 156, 1, 1.8), (640, 1250, 214, -1, .5))))
    else: s += pose(560, 1290, 250, -1, pas=.5)
    return s


# ------------------------------------------------------------ 3 : la flamme devient la galerie
def im3(k):
    """« Au fond, une jeune ouvrière, Catherine, »"""
    s = plein(BF)+charbon(0, 1100, 50, 1380, BN)+p('M-20 -20H1100V260L-20 860Z', BN, op=.6); q = ''
    q += p(poly(lissage([(-300, 560, 1), (-250, -560), (-60, -760), (360, -700), (380, 560, 1)], 10)), BN, op=.55)
    q += tr('M-176 -452Q-190 -700 0 -712Q190 -700 176 -452', INK, 30)+tr('M0 -712V-980', INK, 22)+p(rond(0, -724, 36), 'none', INK, 20)
    q += L([(-130, -470, 1), (-118, -560), (-60, -606, 1), (60, -606, 1), (118, -560), (130, -470, 1)], J)+tr('M-130 -470L-118 -560Q-100 -590 -60 -606H60Q100 -590 118 -560L130 -470Z', INK, 12)+''.join(p(rond(x, -536, 13), INK) for x in (-60, 0, 60))
    q += p('M-250 -476H250L282 -400H-282Z', J, INK, 13)+p('M-250 -476H-60L-96 -400H-282Z', JC, op=.8)
    V = poly(lissage([(-262, -396, 1), (262, -396, 1), (316, -200), (322, 40), (276, 236, 1), (-276, 236, 1), (-322, 40), (-316, -200)], 10))
    if k == 0:
        i_ = plein_loc(J)+p('M-400 -420H400V-210L-400 30Z', JF, op=.45)+L([(0, -330), (70, -190), (150, -60), (130, 110), (0, 190), (-130, 110), (-150, -40), (-60, -150)], PAP)+L([(10, -190), (40, -90), (86, 10), (66, 110), (0, 150), (-66, 110), (-80, 20), (-20, -60)], J)+L([(0, 20), (34, 84), (0, 150), (-34, 84)], B)+p('M-90 176H90V240H-90Z', INK)
    else:
        i_ = plein_loc(SAB)+charbon(-340, 400, -360, 130, '#d6bb88', 5, .8, 92)+p('M-400 -420H400V-330L-400 -60Z', '#cdb27e', op=.7)
        i_ += p('M-400 128H400V300H-400Z', JF)+tr('M-400 128H400', INK, 9)+''.join(tr(f'M{x} 166L{x-16} 196', JN, 14) for x in range(-330, 360, 66))+tr('M-400 164H400', INK, 9)
        for x in (-246, 20, 262): i_ += p(f'M{x-15} -300L{x-20} 130H{x+20}L{x+15} -300Z', INK)+tr(f'M{x-4} -240V60', CAR, 5)
        i_ += L([(-400, -340, 1), (400, -352, 1), (400, -300, 1), (10, -288), (-400, -296, 1)], INK)+tr('M140 -296V-236', INK, 6)+el(140, -208, 26, 28, J, INK, 8)
        i_ += g('translate(122 164) scale(.94)', chariot())+g('translate(-104 164) scale(.96)', catherine())
    q += p(V, PAP)+clip(V, i_)+p(V, 'none', INK, 14)+clip(V, p('M-322 -396H-250L-290 236H-340Z', '#fff6df', op=.55))+tr('M292 -250Q312 -60 296 120', '#fff6df', 10)
    for x in ((-150, 150) if k == 0 else ()): q += tr(f'M{x} -398Q{x*1.28} -60 {x*1.02} 236', INK, 13)
    q += p('M-290 236H290L318 330H-318Z', J, INK, 13)+p('M-318 330H318L334 470Q0 530 -334 470Z', INK)+tr('M-306 392Q0 440 306 392', J, 9)+p('M-290 236H-120L-138 330H-318Z', JC, op=.8)+''.join(el(x, 284, 10, 10, INK) for x in (-230, 230))
    return s+g('translate(540 760) rotate(-5)', q)
def plein_loc(c): return p('M-500 -500H500V500H-500Z', c)


# ------------------------------------------------------------ 4 : la tartine, vue d'en haut, sous deux ombres
def im4():
    """« lui donne la moitié de sa tartine. »"""
    s = plein(BN)+charbon(0, 1100, 40, 1380, INK, 3, 1.1); q = p('M-420 -520H430V500H-420Z', PAP, INK, 12); n = 10; u = 850/n
    for i in range(n):
        for j in range(12):
            o = (i % 2)+(j % 2); q += p(f'M{-420+i*u:.0f} {-520+j*85}h{u:.0f}v85h{-u:.0f}Z', (None, BC, B)[o]) if o else ''
    q = clip('M-420 -520H430V500H-420Z', q)+p('M-420 -520H430V500H-420Z', 'none', INK, 12); s += p('M150 260L1010 180L1100 1210L230 1300Z', '#05080c', op=.5)+g('translate(540 690) rotate(-7)', q)
    G = [(0, -330), (-120, -330), (-216, -286), (-250, -196), (-214, -130), (-236, 60), (-226, 250), (-150, 316), (0, 320)]; Z = [(0, 320, 1), (26, 250, 1), (-18, 170, 1), (30, 90, 1), (-22, 10, 1), (24, -76, 1), (-20, -160, 1), (22, -240, 1), (0, -330, 1)]
    for sg in (-1, 1):
        bord_ = [(x*(-sg), y, 1) if i in (0, 8) else (x*(-sg), y) for i, (x, y) in enumerate(G)]; P_ = bord_+[(x, y, 1) for x, y, _ in Z[1:-1]]; mie = [(x*.86, y*.90, 1) if i in (0, 8) else (x*.84, y*.89) for i, (x, y) in enumerate([b[:2] for b in bord_])]+[(x-sg*(-5), y*.9, 1) for x, y, _ in Z[1:-1]]
        h = p(poly(lissage(P_, 8)), '#071a2b', op=.45); m = cerne(P_, JF, 13)+L(mie, '#fff3d6'); r = random.Random(5+sg)
        for _ in range(26): x, y = sg*r.uniform(46, 180), r.uniform(-250, 250); m += el(round(x), round(y), round(r.uniform(6, 15)), round(r.uniform(5, 10)), SAB)
        m += L([(sg*50, -200), (sg*140, -220), (sg*172, -120), (sg*130, -30), (sg*158, 90), (sg*80, 170), (sg*44, 60), (sg*72, -60)], '#ffe39a', 10)+tr(f'M{sg*84} -170Q{sg*120} -184 {sg*132} -150', '#fff6df', 9)
        t = f'translate({540+sg*(78 if sg > 0 else 62)} {700+sg*26}) rotate({sg*9-6})'; s += g(f'translate({540+sg*70+26} {700+sg*26+30}) rotate({sg*9-6})', h)+g(t, m)
    for x, y, a in ((540, 560, 20), (556, 700, 50), (520, 800, 10), (566, 860, 70), (534, 640, 0), (548, 930, 30)): s += g(f'translate({x} {y}) rotate({a})', p('M-11 -6L8 -9L12 6L-6 9Z', JF))
    return s


# ------------------------------------------------------------ 5 : les pièces font un escalier qui descend
def im5():
    """« Alors, quand la Compagnie baisse les salaires, »"""
    s = plein(B)+charbon(0, 1100, 40, 1380, '#1a68a8', 2)+p('M-20 -20H1100V-20L-20 900Z', BF, op=.75); xs = (128, 352, 560, 752, 930); ns = (15, 11, 7, 4, 1); ws = (150, 138, 124, 112, 100); r = random.Random(3); sol = 1216
    s += p(f'M-20 {sol}H1100V1380H-20Z', INK)+tr(f'M-20 {sol+6}H1100', CAR, 8)
    H = []
    for x, n, w in zip(xs, ns, ws):
        y = sol+20
        for i in range(n):
            dx = r.uniform(-9, 9); e = 46; s += p(f'M{x+dx-w:.0f} {y-e}V{y}A{w} {w*.24:.0f} 0 0 0 {x+dx+w:.0f} {y}V{y-e}Z', JF, INK, 9)+''.join(tr(f'M{x+dx+a*w:.0f} {y-e+w*.24*math.sqrt(1-a*a)+6:.0f}v{e-14}', JN, 5) for a in (-.8, -.6, -.35, -.1, .15, .4, .62, .82))+el(round(x+dx), y-e, w, round(w*.24), J, INK, 9); y -= e
        s += el(x+dx, y, w*.72, w*.155, 'none', JF, 6); H.append((x+dx, y))
    s += pose(H[0][0]-4, H[0][1]+8, 360, 1, coiffe='haut', patron=True, lis=PAP, foulard=None)
    for i, h in ((1, 212), (2, 200), (3, 190), (4, 176)): s += pose(H[i][0], H[i][1]+6, h, 1, pas=.5+i, pen=-7, coiffe=('', 'casquette', 'cheveux', 'casquette', 'casquette')[i], lis=None, foulard=J if i == 4 else None, vent=0, boutons=False)
    for x, y, a in ((1000, 760, 30), (884, 560, -24), (1020, 430, 60)): s += g(f'translate({x} {y}) rotate({a})', el(7, 10, 46, 20, INK)+el(0, 0, 46, 20, J, INK, 8)+el(0, 0, 30, 11, 'none', JF, 5))+tr(f'M{x-16} {y-60}V{y-150}M{x+18} {y-50}V{y-110}', PAP, 7)
    return s


# ------------------------------------------------------------ 6 : le cri
def im6():
    """« les mineurs se mettent en grève. » Une pioche coincée dans la grande roue : la mine s'arrête."""
    cx, cy = 500, 640; s = rayons(cx, cy, B, BF, J, 24)
    s += tr(f'M{cx-447} {cy}V1400', INK, 26)+tr(f'M{cx-447} {cy}V1400', SAB, 9)                      # le câble, tendu
    q = p(rond(0, 0, 440), 'none', INK, 96)+p(rond(0, 0, 440), 'none', J, 68)+p(rond(0, 0, 440), 'none', JF, 12)
    for k in range(8):
        a = k*math.pi/4+.2; u, v = C(a), S(a); q += fil([(70*u, 70*v), (404*u, 404*v)], INK, 50)+fil([(70*u, 70*v), (400*u, 400*v)], J, 28)+fil([(70*u-7*v, 70*v+7*u), (400*u-7*v, 400*v+7*u)], JC, 7)
        q += el(round(440*C(a+.39)), round(440*S(a+.39)), 12, 12, INK)
    q += p(rond(0, 0, 98), J, INK, 14)+p(rond(0, 0, 46), INK)+p(rond(0, 0, 17), J)
    s += p(rond(cx+26, cy+30, 470), 'none', '#0a2236', 60, .45)+g(f'translate({cx} {cy})', q)
    def pioche(c1, c2, b): return cerne([(-22, -330, 1), (22, -330, 1), (27, 560), (34, 760, 1), (-34, 760, 1), (-27, 560)], c1, b)+(tr('M-8 -240Q-14 200 -12 700', '#e9a53a', 7) if c1 != INK else '')+cerne([(-400, -222, 1), (-230, -346), (-64, -398, 1), (64, -398, 1), (230, -346), (400, -222, 1), (226, -284), (60, -306, 1), (-60, -306, 1), (-226, -284)], c2, b)+(tr('M-330 -268Q-200 -350 -60 -372', BC, 9) if c2 != '#0a2236' else '')
    s += g('translate(640 742) rotate(38)', p(poly([(-27, -330), (27, -330), (34, 760), (-34, 760)]), '#0a2236', op=.45))
    s += g('translate(606 704) rotate(38)', pioche(JN, INK, 12))
    for a in (-1.9, -1.55, -1.2, -.85, -.5): s += fil([(846+150*C(a), 398+150*S(a)), (846+236*C(a), 398+236*S(a))], PAP, 15)       # le choc
    return s


# ------------------------------------------------------------ 7 : la graine
def im7():
    """« C'est germinal, le mois où les graines germent. » Dans la graine, un mineur."""
    s = plein(J)+p('M-20 -20H1100V60L-20 300Z', JC)+p(poly(lissage([(-40, 330, 1), (180, 306), (430, 326), (700, 300), (1120, 330, 1), (1120, 1400, 1), (-40, 1400, 1)], 8)), BN)+charbon(0, 1100, 420, 1400, '#143a59', 4, 1.15)
    for x in range(40, 1080, 92): s += g(f'translate({x} {318+6*S(x)}) scale({.9+.3*S(x*3):.2f})', tr('M0 4L-18 -24M0 4L0 -36M0 4L16 -28', INK, 7))
    s += T('M548 470C520 420 600 360 560 250C540 190 560 160 556 120', 40)+tr('M548 470C520 420 600 360 560 250C540 190 560 160 556 120', VERT, 22)
    for sg, a in ((-1, -8), (1, 12)): s += g(f'translate(556 130) rotate({a}) scale({sg} 1)', cerne([(0, 0, 1), (60, -76), (170, -104), (262, -70, 1), (200, 4), (90, 24)], VERT, 12)+tr('M14 -4Q110 -56 226 -68M80 -34L104 -72M130 -52L160 -88M96 -40L126 -14', '#256b39', 7))
    for d in ('M470 1180C440 1250 380 1260 340 1380', 'M540 1196C550 1270 520 1300 540 1390', 'M620 1180C650 1240 720 1250 740 1380', 'M430 1150C360 1190 300 1180 220 1230', 'M660 1150C740 1180 790 1170 870 1220'): s += T(d, 30)+tr(d, PAP, 14)
    O = [(548, 452, 1), (700, 520), (838, 680), (870, 880), (790, 1080), (640, 1186), (540, 1204), (430, 1184), (280, 1080), (206, 880), (244, 680), (394, 520)]
    s += p(poly(lissage(O, 10)), '#050d15', op=.6).replace('<path', '<path transform="translate(26 26)"')+cerne(O, JF, 15, 10); I = [(540+(x-540)*.84, 838+(y-838)*.84, *z) for x, y, *z in O]; s += cerne(I, J, 9, 10)+clip(poly(lissage(I, 10)), p('M0 300H1080V640L0 1010Z', JC, op=.75))
    s += tr('M262 800Q270 660 380 566', '#fff6df', 15)
    # le mineur, accroupi, la tête sur les genoux ; sa lampe entre les pieds
    q = membre([(150, -70), (-60, -250), (-90, -50)], (76, 62, 44))+g('translate(-62 0) scale(1.25)', K.soulier(0, 0, -1))+L([(70, -40, 1), (210, -40), (268, -180), (230, -350), (120, -470), (10, -500), (-50, -430), (20, -330), (40, -200)], INK)+tr('M232 -110Q270 -230 210 -350Q160 -430 90 -462', PAP, 10)
    q += g('translate(168 -226) rotate(-34) scale(-1.5 1.5)', L(TETE, INK)+L([(-50, -284, 1), (-62, -316), (-40, -346), (10, -352), (42, -326), (48, -306, 1), (78, -292, 1), (72, -282, 1), (36, -292), (-6, -286)], INK)+tr('M-44 -292Q0 -300 44 -304', PAP, 8))
    q += membre([(60, -400), (40, -200), (-130, -190)], (56, 46, 32))+tr('M28 -330Q0 -230 30 -168L-110 -158', CAR, 8)+L([(20, -478), (76, -470), (96, -420), (50, -396), (-6, -430)], PAP)
    return s+g('translate(566 1076) scale(.80)', q)


# ------------------------------------------------------------ 8 : la cage
def im8():
    """« Étienne descend quand même. » La cage tombe dans le puits, pleine d'hommes."""
    s = plein(BF)+briques(-60, 1100, -20, 1380, '#0e3d60', 150, 66, 3, .12, '#0f4064')+p('M-20 -20H1100V560L-20 1040Z', BN, op=.55)+p('M170 -20H910V1380H170Z', '#081a2a')
    for x in (196, 884): s += p(f'M{x-16} -20H{x+16}V1380H{x-16}Z', JN, INK, 8)+''.join(tr(f'M{x-16} {y}H{x+16}', INK, 6) for y in range(30, 1380, 120))
    r = random.Random(2)
    for _ in range(26): x = r.choice((r.uniform(226, 270), r.uniform(812, 858), r.uniform(290, 800))); y = r.uniform(-20, 190 if 280 < x < 810 else 1200); s += tr(f'M{x:.0f} {y:.0f}v{r.uniform(60, 190):.0f}', BC, r.choice((4, 6)), .7)
    q = tr('M0 -560V-1100', INK, 22)+tr('M0 -560V-1100', SAB, 7)+tr('M-250 -420L0 -560L250 -420', INK, 24)+tr('M-250 -420L0 -560L250 -420', J, 9)+p('M-300 -430H300V-370H-300Z', J, INK, 13)+p('M-300 -430H-40L-80 -370H-300Z', JC, op=.8)
    for e in range(3):
        y = -370+e*286; q += p(f'M-284 {y}H284V{y+236}H-284Z', PAP, INK, 12)+clip(f'M-278 {y+6}H278V{y+230}H-278Z', p(f'M-284 {y}H284V{y+40}L-284 {y+190}Z', SAB)+''.join(g(f'translate({x} {y+620}) scale({-sg*.66} .66)', homme(coiffe=cf, foulard=f, vent=0, lis=JF, pen=a)) for x, sg, cf, f, a in ([(-196, 1, 'casquette', None, 0), (-66, -1, 'cheveux', None, 3), (74, 1, 'casquette', J, 0), (206, -1, 'casquette', None, -2)], [(-210, -1, 'cheveux', None, 0), (-70, 1, 'casquette', None, 2), (70, 1, 'cheveux', None, 0), (200, 1, 'casquette', None, 3)], [(-190, 1, 'casquette', None, 0), (-56, 1, 'casquette', None, 2), (84, -1, 'cheveux', None, 0), (212, -1, 'casquette', None, 0)])[e]))
        q += p(f'M-284 {y}H284V{y+236}H-284Z', 'none', INK, 12)+''.join(tr(f'M{x} {y+150}V{y+236}', INK, 8) for x in range(-236, 260, 59))+tr(f'M-284 {y+150}H284', INK, 9)+p(f'M-300 {y+236}H300V{y+286}H-300Z', J, INK, 13)+''.join(el(x, y+261, 8, 8, INK) for x in (-250, -125, 0, 125, 250))+p(f'M-294 {y+242}H-150L-176 {y+280}H-294Z', JC, op=.8)
    return s+p('M262 1206H850V1380H262Z', '#050f18')+g('translate(540 716) rotate(2.5)', q)


# ------------------------------------------------------------ 9 : la plaine
def im9():
    """Un paysage du livre dans ce style : la plaine gelée, le train de charbon, la grande fumée."""
    s = plein(B)+p('M-20 -20H1100V-20L-20 560Z', '#3a8ac9')
    s += L([(868, 640, 1), (850, 520), (900, 430), (820, 330), (560, 300), (300, 190), (-40, 210, 1), (-40, -30, 1), (330, -30, 1), (640, 110), (940, 210), (1010, 380), (960, 500), (912, 640, 1)], INK)+tr('M40 120Q300 90 520 200Q760 290 880 320M120 20Q380 20 600 150', CAR, 10)
    for x, l, h in ((210, 300, 250), (560, 220, 150)): s += cerne([(x-l, 760, 1), (x-l*.3, 760-h*.8), (x, 760-h, 1), (x+l*.4, 760-h*.66), (x+l, 760, 1)], BF, 9)+L([(x, 766-h, 1), (x+l*.38, 764-h*.62), (x+l*.95, 758, 1), (x+l*.1, 758, 1), (x+l*.16, 760-h*.5)], BN)
    s += g('translate(880 770) scale(.78)', p('M-10 0V-190H64V0Z', INK)+p('M-22 -206H76V-176H-22Z', J, INK, 8)+p('M-240 0V-90L-150 -150L-60 -90V0Z', INK)+p('M90 0V-120L190 -180L300 -120V0Z', INK)+tr('M-256 -84L-150 -156L-46 -84M80 -114L190 -188L310 -114', PAP, 16)+''.join(p(f'M{x} -64h28v34h-28Z', J) for x in (-200, -140, 120, 176, 232)))
    s += p('M-20 760H1100V1380H-20Z', PAP)+T('M-20 760H1100', 9)+p('M-20 840H1100V866H-20Z', SAB)+''.join(tr(f'M{x} 842V866', JN, 12) for x in range(0, 1100, 44))+T('M-20 840H1100', 10)
    for i, x in enumerate((-40, 214, 468, 722)): s += g(f'translate({x+40} 836) scale(.80)', chariot())+(tr(f'M{x+150} 790H{x+186}', INK, 10) if i < 3 else '')
    s += g('translate(964 836) scale(.86)', p('M-120 -60V-120H30V-196H130V-60Z', J, INK, 11)+p('M50 -176H110V-126H50Z', PAP, INK, 8)+p('M-104 -120L-112 -200H-66L-74 -120Z', INK)+''.join(el(a, -28, 30, 30, INK)+el(a, -28, 12, 12, J) for a in (-76, 0, 84)))
    s += p('M-20 866H1100V1040L-20 1260Z', '#fbf2dd')+p('M-20 1380V1290Q400 1180 1100 1190V1380Z', BC)+touffes(0, 1080, 930, 1170, 20, '#d9c08c', 5)+touffes(0, 1080, 1290, 1370, 14, B, 7)
    for x, h, y in ((120, 640, 1230),): s += p(f'M{x-11} {y}V{y-h}H{x+11}V{y}Z', INK)+p(f'M{x-76} {y-h+34}H{x+76}V{y-h+54}H{x-76}Z', INK)+''.join(el(x+a, y-h+26, 9, 12, J) for a in (-64, 64))
    for d in (-64, 64): s += T(f'M{120+d} 614Q560 740 {1120+d} 640', 5)
    return s+p(poly([(440, 1250), (640, 1250), (330, 1390), (20, 1390)]), B, op=.55)+pose(540, 1258, 560, 1, pas=.5, pen=5)


I = {'1a': ('1 · Un homme seul…', lambda: im1(0)), '1b': ('1 · … son ombre : la foule', lambda: im1(1)), '2a': ('2 · La mine…', lambda: im2(0)), '2b': ('2 · … devient une bête', lambda: im2(1)), '3a': ('3 · La lampe…', lambda: im3(0)), '3b': ('3 · … Catherine dedans', lambda: im3(1)),
     '4': ('4 · La tartine partagée', im4), '5': ('5 · Les salaires baissent', im5), '6': ('6 · La grève', im6), '7': ('7 · La graine', im7), '8': ('8 · La cage', im8), '9': ('9 · La plaine', im9)}
if __name__ == '__main__':
    O = Path('out/germinal-atelier-2'); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or I: Image.fromarray(image(I[k][1]())).save(O/f'{k}.png')
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 440, 554; im = Image.new('RGB', (6*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(I):
        x, y = 14+i % 6*(w+14), 14+i//6*(h+54); d.text((x, y), I[k][0], '#241e21', font=F)
        if (O/f'{k}.png').exists(): im.paste(Image.open(O/f'{k}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
