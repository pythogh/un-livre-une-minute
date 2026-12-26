"""Livre 2 · mêmes dessins, plus de détails : le télégramme (3), la plage du meurtre (16 à 21), le procès (22 à 25), la cellule (26), la prison (27, 28), la foule (29).
Proposition, images fixes ; en attente de validation. PYTHONPATH=outils python3 …/lot23.py [début fin | instants…]
Chaque détail s'accroche juste après un dessin qui existe déjà : il en suit la place, la taille et le mouvement."""
from lot22 import *
import lot22 as L22, lot1 as L1, lot2 as L2, lot3 as L3, lot14 as L14
from affiche import _f
OUT = 'out/camus-lot23'
APRES, AVANT = [], []
def suit(dessin_, plus): APRES.append((dessin_, plus))


# ------------------------------------------------------------ 3 : un vrai formulaire
def formulaire():
    T = lambda x, y, m, h, c='#8a7a58', e=1: f'<text x="{x}" y="{y}" font-family="Liberation Mono" font-weight="bold" font-size="{h}" letter-spacing="{e}" fill="{c}">{m}</text>'
    s = ''.join(T(x, 164, m, 21) for x, m in ((54, 'ORIGINE'), (330, 'NUMÉRO'), (540, 'MOTS'), (690, 'DÉPÔT')))+T(54, 200, 'MARENGO', 27, '#5a4d38')+T(330, 200, '214', 27, '#5a4d38')+T(540, 200, '4', 27, '#5a4d38')+T(690, 200, '10 H 05', 27, '#5a4d38')
    s += tr('M40 136V214M312 136V214M522 136V214M672 136V214M840 136V214M40 214H840', '#d3bd88', 3)
    s += T(54, 604, 'REMIS À', 21)+f'<text x="190" y="610" font-family="Liberation Serif" font-style="italic" font-size="38" fill="{BF}">M. Meursault</text>'+''.join(f'<path d="M{x} {y}H838" stroke="#cdb988" stroke-width="3" stroke-dasharray="3 9" fill="none"/>' for x, y in ((180, 626), (54, 700), (430, 770), (430, 840), (430, 910)))
    s += ''.join(el(x, 1210, 7, 7, '#e0d2ad') for x in range(10, 880, 24))+p('M0 0H880V6H0Z', '#154a86')+T(54, 1010, 'À REMETTRE EN MAINS PROPRES', 20)
    return s+p('M880 1222L880 1130L800 1222Z', '#e0d2ad')+p('M880 1130L800 1222L806 1140Z', CR)
TELEGR = lru_cache(None)(lambda: L3.telegramme3(dedans=formulaire()))
L3.TELEGRAMME = TELEGR


# ------------------------------------------------------------ 16 à 21 : le rocher, la grève. Le sable vide de 18 à 20 reste vide.
G1, G2 = '#3a3438', '#14294b'
suit(tr('M690 1000L712 930M1010 700L1060 640L1050 560', BN, 8), p('M812 330L770 520L742 660L790 560L838 420Z', G2)+p('M960 520L930 700L980 820L1040 700L1010 400Z', '#17315a')+p('M640 790L668 800L650 920L618 960Z', G2)+tr('M860 470L842 600L872 700L850 820M930 380L905 440M760 760L742 880L764 960M900 860L880 960M1050 420L1100 360', G1, 7)+''.join(p(f'M{x} {y}l16 -9l14 7l-5 11l-20 2Z', G1) for x, y in ((820, 760), (900, 610), (700, 880), (1010, 900), (850, 960))))
suit(p('M1066 640L1050 800L1120 880L1180 700L1180 560Z', BN), p('M1330 600L1300 760L1420 860L1520 640L1700 380Z', G2)+p('M1180 560L1240 680L1200 860L1120 880L1180 700Z', '#17315a')+tr('M1270 640L1250 760L1290 880M1400 560L1390 640M1100 900L1090 850', G1, 8))
@lru_cache(None)
def greve():
    """Une ligne d'algues laissée par la mer, des galets, des coquillages, un bois flotté."""
    r = random.Random(17); s = ''
    for i in range(46): u = i/45; x = -60+760*u; y = 812-150*u**1.1+r.uniform(-5, 5); s += tr(f'M{x:.0f} {y:.0f}q{r.uniform(4, 12):.0f} {r.uniform(-9, 9):.0f} {r.uniform(12, 24):.0f} {r.uniform(-4, 4):.0f}', JF, 4)
    for _ in range(26):
        x, y = r.uniform(-300, 1400), r.uniform(1050, 1400); k = .5+(y-1000)/500
        s += p(f'M{x:.0f} {y:.0f}l{-20*k:.0f} {11*k:.0f}h{16*k:.0f}l{18*k:.0f} {-9*k:.0f}Z', JF)+el(x+4*k, y-3*k, 11*k, 7*k, INK if r.random() < .35 else CR)
    s += p('M930 1150L812 1206L836 1212L968 1164Z', JF)+p('M806 1186Q880 1150 990 1146L1012 1128L1016 1140L1000 1154Q900 1172 812 1200Z', '#7d4a12')+tr('M850 1184Q910 1164 960 1158', '#a86a00', 4)
    return s+p('M188 1258q22 -34 46 0q-23 17 -46 0Z', CR)+tr('M211 1240v20M201 1244l4 16M221 1244l-4 16', SAB, 3)
suit(grains(-60, 1140, 830, 1420, 58, 3, JO), greve())
@lru_cache(None)
def galets():
    r = random.Random(19); s = ''
    for _ in range(150):
        x, y = r.uniform(-1700, 2800), 1100+2900*r.random()**1.4; k = .9+(y-1000)/1100; s += p(f'M{x:.0f} {y:.0f}l{-20*k:.0f} {11*k:.0f}h{16*k:.0f}l{18*k:.0f} {-9*k:.0f}Z', JF)+el(x+4*k, y-3*k, 11*k, 7*k, INK if r.random() < .3 else CR)
    return s
suit(grains(-1700, 2800, 1100, 4000, 70, 8, JO), galets())
suit(p('M-1800 420H3000V900H-1800Z', BF), p(poly(lissage([(-1800, 424, 1), (-1800, 330), (-900, 352), (-300, 366), (-60, 384), (60, 400), (118, 424, 1)], 8)), '#123a70')+voile(150, .01, 0, CR, INK))
@lru_cache(None)
def greve21():
    r = random.Random(23); s = ''
    for _ in range(24):
        x, y = r.uniform(-20, 1100), r.uniform(1150, 1400); k = .5+(y-1100)/420; s += p(f'M{x:.0f} {y:.0f}l{-18*k:.0f} {10*k:.0f}h{14*k:.0f}l{18*k:.0f} {-8*k:.0f}Z', '#7d4a12')+el(x+4*k, y-3*k, 10*k, 6*k, PAP if r.random() < .5 else INK)
    return s+''.join(el(20+26*i, 1066-2*i+(5 if i % 2 else -3), 9, 4, '#9c6400') for i in range(8))
suit(grains(-60, 1140, 1030, 1420, 32, 5, '#9c6400'), greve21())


# ------------------------------------------------------------ 22 : le tribunal ; il y fait si chaud que tout le monde s'évente, comme dans le roman
@lru_cache(None)
def tribunal():
    """Colonnes, corniche et rampes ; l'escalier reste au milieu."""
    s = ''; A, B_, D = '#1a5296', '#123f7a', '#0f3568'
    for sg in (-1, 1):
        for x, w, y0 in ((452, 74, 116), (326, 0, 0)):
            if not w: continue
            X = 540+sg*x; s += carre(X-w/2, y0, w, 1000, A)+carre(X+(w/2-18 if sg < 0 else w/2-18), y0, 18, 1000, B_)+''.join(carre(X-w/2+a, y0+14, 5, 1000, B_) for a in (14, 28, 42))+carre(X-w/2-14, y0-14, w+28, 18, '#2a68b4')+carre(X-w/2-24, y0-32, w+48, 20, A)
    s += carre(-60, 40, 1200, 26, A)+carre(-60, 66, 1200, 10, D)+carre(-60, 20, 1200, 8, '#2a68b4')+''.join(carre(x, 44, 12, 18, B_) for x in range(-50, 1140, 30))
    return s
def eventail(x, y, k, a): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k})', ''.join(p(f'M0 0L{60*S(math.radians(b)):.1f} {-60*C(math.radians(b)):.1f}L{60*S(math.radians(b+17)):.1f} {-60*C(math.radians(b+17)):.1f}Z', JF if i % 2 else JA) for i, b in enumerate(range(-68, 60, 17)))+tr('M0 0V16', INK, 6))
_marches = L3.marches
@lru_cache(None)
def marches22(): return _marches()+''.join(p(f'M{540+sg*640} 1060L{540+sg*215} 440H{540+sg*233}L{540+sg*676} 1060Z', '#0f3568')+p(f'M{540+sg*634} 1012L{540+sg*213} 412H{540+sg*233}L{540+sg*676} 1012V1034L{540+sg*233} 426H{540+sg*213}L{540+sg*634} 1034Z', '#5b97de')+''.join(tr(f'M{540+sg*mix(655, 224, (i/12)**.8):.0f} {mix(1050, 440, (i/12)**.8):.0f}v{-mix(40, 22, (i/12)**.8):.0f}', '#5b97de', 5) for i in range(13)) for sg in (-1, 1))
L3.marches = marches22
_plan22 = L3.plan22
def public(t):
    """Des chapeaux, des chignons, et les éventails qui battent."""
    s = ''
    for i in range(4):
        for sg in (-1, 1):
            x, y, k = 540+sg*(330+i*92)+3*S(2*t+i+sg), 1150+i*26, 1.0+.12*i; j = i+2*(sg > 0)
            s += g(f'translate({x:.1f} {y-10*k:.1f}) scale({k})', p('M-40 -8Q0 4 40 -8L25 -14L22 -38Q0 -48 -22 -38L-25 -14Z', '#0a1a33')+p('M-25 -15Q0 -9 25 -15L24 -23Q0 -17 -24 -23Z', '#2a5592') if j % 3 == 0 else el(0, -30, 12, 11, '#07111f') if j % 3 == 1 else '')
            if (i+(sg > 0)) % 2 == 0: s += eventail(x-sg*44*k, y+38*k, .62*k, 20*S(5.2*t+i*1.3+sg)-sg*12)
    return s
def plan22(t):
    s = _plan22(t); k = _f(47.60, 48.35, t); d = f'translate(0 {1000*(1-sort(.2, 1, k)):.0f})'; m = marches22(); s = s.replace(m, g(d, '')*0+m, 1)
    a = s.index('>', s.index('<g'))+1; f = fond(teinte(NUIT, BF, k)); s = s.replace(f, f+(tribunal() if k >= 1 else ''), 1); return s[:-4]+(public(t) if k >= 1 else '')+'</g>'
L3.plan22 = plan22


# ------------------------------------------------------------ 23 : la balance, en vrai métal ; 24, 25 : la robe et la terre craquelée
def plateau(x, y, w=330):
    s = ''
    for sg in (-1, 1):
        X = x+sg*(w/2-10); n = 15; s += tr(f'M{x} {y-330}L{X} {y}', INK, 3)+''.join(el(mix(x, X, (i+.5)/n), mix(y-330, y, (i+.5)/n), 5.5, 8.5, 'none', INK, 4.5) for i in range(n))
    return s+p(f'M{x-w/2-14} {y}H{x+w/2+14}Q{x+w/2-30} {y+66} {x} {y+70}Q{x-w/2+30} {y+66} {x-w/2-14} {y}Z', INK)+p(f'M{x-w/2-14} {y}H{x+w/2+14}V{y+12}H{x-w/2-14}Z', JA)+tr(f'M{x-w/2+30} {y+32}Q{x} {y+58} {x+w/2-30} {y+32}', '#4a4448', 5)+el(x, y+76, 9, 9, JF)+el(x, y-334, 12, 12, 'none', JF, 6)
L3.plateau = plateau
_plan23 = L3.plan23
def plan23(t):
    s = _plan23(t)
    if not 50.62 < t < 54.12: return s
    q = ''.join(carre(540-w/2, y, w, 9, JF)+carre(540-w/2+4, y+13, w-8, 4, '#4a4448') for y, w in ((430, 66), (660, 72), (900, 78), (1064, 92)))+p('M516 700Q540 740 564 700L568 860Q540 900 512 860Z', '#3a3438')+el(540, 780, 13, 13, JF)+el(540, 780, 6, 6, INK)
    q += p('M372 1160V1140H708V1160Z', INK)+carre(372, 1138, 336, 6, JF)+tr('M430 1128Q540 1072 650 1128', '#4a4448', 5)+el(540, 330, 30, 30, 'none', JF, 6)
    i = s.rindex('<circle') if '<circle' in s else s.rindex('<ellipse'); return s[:i]+q+s[i:]
L3.plan23 = plan23
suit(carre(-20, 1150, 1120, 12, PAP), ''.join(tr(f'M{540+(x-540)*.8:.0f} 1165L{540+(x-540)*1.5:.0f} 1400', '#1a5fab', 4) for x in range(-300, 1500, 130))+''.join(tr(f'M-20 {y}H1100', '#1a5fab', 4) for y in (1196, 1246, 1320)))
@lru_cache(None)
def terre24():
    r = random.Random(41); s = ''
    for x0, y0, a0 in ((150, 800, .5), (930, 860, 2.4), (300, 1180, .1), (860, 1240, 3.3), (90, 1060, -.5)):      # la terre craque de chaleur
        x, y, a = x0, y0, a0; d = f'M{x} {y}'
        for i in range(7):
            a += r.uniform(-.7, .7); x += 34*C(a); y += 15*S(a)+3; d += f'L{x:.0f} {y:.0f}'
            if i in (2, 4): d += f'l{26*C(a+1.2):.0f} {12*S(a+1.2):.0f}M{x:.0f} {y:.0f}'
        s += tr(d, JF, 4)
    for x, y, k in ((60, 760, .5), (1010, 770, .55), (180, 930, .8), (900, 1010, .8), (980, 1150, 1.1), (110, 1290, 1.3)): s += pierre(x, y, k)
    return s+''.join(touffe(x, y, k) for x, y, k in ((240, 760, 1.2), (820, 748, 1.1), (1040, 930, 1.7), (40, 900, 1.6), (210, 1330, 2.3), (930, 1340, 2.4)))
suit(grains(-40, 1120, 800, 1390, 36, 4, JO), terre24())
PLIS = tr('M430 250Q400 420 402 596M470 300Q452 480 452 596M650 250Q680 420 678 596M610 300Q628 480 628 596M300 260Q330 330 326 440M780 260Q750 330 754 440', '#3a3438', 8)+tr('M410 190Q470 230 486 330M670 190Q610 230 594 330', '#4a4448', 6)+''.join(el(540, y, 7, 7, JF) for y in range(372, 590, 42))+p('M626 296l26 0l-4 40l-9 -9l-9 9Z', BL)+el(639, 344, 13, 13, JF)
import re as _re
RABAT = _re.compile(r'<path d="M518 146H562L590 330H490Z?"')


# ------------------------------------------------------------ 26 : la cellule
@lru_cache(None)
def cellule26():
    """Les jours comptés au mur, une fissure, un anneau ; au sol, les dalles, la cruche, la gamelle et le bat-flanc."""
    s = ''
    for j in range(3):
        for i in range(5 if j < 2 else 3): x, y = 96+i*96, 74+j*78; s += ''.join(tr(f'M{x+13*a} {y+(a*7) % 5}v44', '#8fb8ea', 5) for a in range(4))+tr(f'M{x-10} {y+36}L{x+50} {y+6}', '#8fb8ea', 5)
    s += tr('M1012 380L990 440L1020 500L1000 560L1030 610M1020 500L1056 520', BN, 5)+tr('M900 10L920 60L904 110', BN, 5)+el(1024, 800, 26, 30, 'none', BN, 9)+carre(1010, 754, 28, 22, BN)
    s += ''.join(tr(f'M-20 {y}H1100', '#17345f', 5) for y in (1176, 1250))+''.join(tr(f'M{540+(x-540)*a:.0f} {y0}L{540+(x-540)*b:.0f} {y1}', '#17345f', 5) for j, (y0, y1, a, b) in enumerate(((1132, 1176, 1, 1.1), (1176, 1250, 1.1, 1.26), (1250, 1400, 1.26, 1.6))) for x in range(-200+90*(j % 2), 1300, 190))
    s += p('M-20 1258H396L430 1288V1320H-20Z', '#17345f')+p('M-20 1236Q180 1222 390 1240L424 1276Q200 1266 -20 1282Z', BL)+''.join(p(f'M{x} {1236-3}l22 0l30 42l-22 0Z', CR) for x in (40, 140, 240, 336))+carre(-20, 1286, 450, 14, '#2a5592')+carre(380, 1300, 22, 70, '#17345f')
    s += p('M900 1330Q872 1270 896 1226Q904 1210 902 1192H950Q948 1210 956 1226Q980 1270 952 1330Z', CR)+p('M934 1330Q962 1270 938 1226Q930 1210 932 1192H950Q948 1210 956 1226Q980 1270 952 1330Z', SAB)+tr('M900 1204Q858 1214 880 1270', CR, 10)+carre(898, 1186, 56, 9, PAP)+el(1026, 1316, 46, 11, SAB)+p('M980 1316Q984 1348 1006 1350H1046Q1068 1348 1072 1316Q1026 1334 980 1316Z', CR)
    return s
_cellule = L2.cellule
def cellule(t): return _cellule(t)+cellule26()
L2.cellule = cellule


# ------------------------------------------------------------ 27, 28 : la ville endormie, derrière la prison
V1, V2, V3 = '#0b1a33', '#102546', '#17345f'
def palme(x, y, h, k, c): return tr(f'M{x} {y}Q{x+4*k} {y-h/2} {x+12*k} {y-h}', c, 7*k)+''.join(tr(f'M{x+12*k} {y-h}q{30*k*C(a):.0f} {30*k*S(a)-14*k:.0f} {56*k*C(a):.0f} {44*k*S(a)+12*k:.0f}', c, 6*k) for a in (-2.9, -2.4, -1.8, -1.2, -.7, -.2, .3, 2.9))
@lru_cache(None)
def ville27():
    r = random.Random(29); s = ''
    for a, b, h0 in ((-280, 238, 58), (804, 1380, 74)):          # deux rangs de maisons, sans lumière franche
        for rg, c, hh in ((0, V2, 1.5), (1, V1, .9)):
            x = a+r.uniform(0, 20)
            while x < b-26:
                w = min(r.uniform(38, 74), b-x); h = h0*hh*r.uniform(.6, 1.2); s += carre(x, 1012-h, w, h, c)+carre(x-3, 1012-h-5, w+6, 6, V3 if rg else c)
                if rg: s += ''.join(carre(x+9+18*i, 1012-h+14, 7, 12, '#2a5592' if r.random() < .16 else '#050c1a') for i in range(int((w-14)//18)+1) if h > 34)
                x += w+r.uniform(-4, 5)
    s += p('M906 884a22 22 0 0 1 44 0Z', V2)+carre(1006, 842, 16, 120, V2)+p('M1003 842h22l-11 -20Z', V2)+palme(150, 1014, 96, .8, V1)+palme(64, 1014, 74, .7, V1)+palme(1046, 1014, 88, .8, V1)
    return s
@lru_cache(None)
def devant27():
    """Au premier plan : le chemin de ronde, des agaves, un muret ; au large, deux barques."""
    s = ''.join(g(f'translate({x} {y}) scale({k})', p('M-30 0H34L22 11H-20Z', '#050c1a')+tr('M2 0V-34', '#050c1a', 4)) for x, y, k in ((116, 1064, 1), (930, 1048, .8)))
    s += ''.join(g(f'translate({x} {y}) scale({k})', ''.join(p(f'M-5 0Q{a*.5-4:.0f} {b*.6:.0f} {a} {b}Q{a*.5+7:.0f} {b*.4:.0f} 6 2Z', c) for a, b, c in ((-34, -14, V3), (34, -16, V3), (-24, -34, V2), (25, -36, V3), (-9, -46, V2), (9, -48, V3)))) for x, y, k in ((80, 1190, 1.3), (960, 1216, 1.6), (240, 1300, 1.9), (820, 1350, 2.1)))
    return s+p('M500 1124H560L640 1400H380Z', V1)+''.join(tr(f'M{x} {y}q14 -5 {w} 0', V3, 4) for x, y, w in ((330, 1180, 40), (700, 1200, 52), (150, 1250, 60), (900, 1290, 60), (640, 1330, 70)))
_rivage, _prison = L14.rivage, L14.prison
def rivage(t): return ville27()+_rivage(t)+devant27()
def prison(t):
    s = _prison(t); s += ''.join(carre(x, y, 30, 12, '#0a1730') for x, y in ((250, 838), (330, 856), (520, 838), (620, 860), (270, 960), (400, 990), (560, 970), (650, 1000), (300, 1050), (610, 1060)))
    s += p('M430 1122V1046A30 30 0 0 1 490 1046V1122Z', '#0a1730')+tr('M430 1122V1046A30 30 0 0 1 490 1046V1122', V3, 4)+''.join(tr(f'M{x} 800v-14M{x} 786l12 -6', V3, 3) for x in range(236, 690, 34))+tr('M236 788H690', V3, 2.5)
    return s+carre(722, 776, 62, 10, V3)+carre(734, 742, 38, 4, V3)
L14.rivage, L14.prison = rivage, prison


# ------------------------------------------------------------ 29 : la place mouillée sous les parapluies
@lru_cache(None)
def pave29():
    r = random.Random(37); s = ''
    for j in range(30):
        y = -20+48*j; s += tr(f'M-20 {y}H1100', '#1b559a', 4)+''.join(tr(f'M{x+(34 if j % 2 else 0)} {y}v48', '#1b559a', 4) for x in range(-40, 1140, 68))
    for _ in range(12): x, y, a = r.uniform(0, 1080), r.uniform(0, 1360), r.uniform(46, 92); s += el(x, y, a, a*.62, '#1f6fc4')+tr(f'M{x-a*.5:.0f} {y-a*.12:.0f}q{a*.3:.0f} -10 {a*.6:.0f} 0', '#8fb8ea', 4)
    return s


def episode(t):
    s = L22.episode(t)
    for a, b in APRES: s = s.replace(a, a+b)
    if t > 68.02: s = s.replace(fond(BF, 1), fond(BF, 1)+pave29())
    if 54.9 < t < 59.4: m = RABAT.search(s); s = s[:m.start()]+PLIS+s[m.start():] if m else s
    return s
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
