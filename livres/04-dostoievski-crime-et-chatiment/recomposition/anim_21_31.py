"""Livre 4 · plans 21 à 31 animés avec leurs raccords, calés sur la voix. Les 26 et 27 sont dédoublés.
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/anim_21_31.py [début fin [instants…]]"""
import copy, io, math, random, re, sys, concurrent.futures as cf
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np, resvg_py
from PIL import Image
ICI = Path(__file__).resolve().parent
import planches as Q, affiches as A, affiches2 as B, affiches3 as C
from affiches import L, p, tr, el, g, clip, poly, lissage, HOMME, INK, OCRE, SABLE, CREAM, NOIX, BRUN, ROUGE, ET, _c
from anim_1_3 import rampe, sort, S, mv, FPS, W, H
from anim_4_10 import arbre, net, suite, mix, vol, contour, polygone
from anim_11_20 import plan20, amorti
from personnages import bicorne, profil, CORPS
from harmonise import REFLET
from matiere import matiere
sys.path.append(str(ICI.parent/'essais'))
import raccords_prototypes as RP

DEBUT, FIN = 46.0, 88.0
OUT = Path('out/anim-21-31')
R = '#bc2332'; BX = '#5c1420'
FOND = lambda c, op=1: p('M-10 -10H1100V1400H-10Z', c, op=op)
def teinte(a, b, k): return '#%02x%02x%02x' % tuple(round(mix(int(a[i:i+2], 16), int(b[i:i+2], 16), k)) for i in (1, 3, 5))


# ------------------------------------------------------------ 20 → 21 : le soleil se couche sur la pierre, se lève sur la fièvre
def plan21(t):
    z = list(arbre(21)[1]); k = sort(46.40, 47.30, t); f = rampe(47.40, 48.0, t)
    x, y, r = mix(760, 403, k), mix(1500, 573, k), mix(213, 257, k)
    q = FOND(R)
    for i in range(1, 17):                                   # les anneaux naissent du soleil, sur « fièvre »
        rr = 258+28*((i-1+(t*1.6) % 1)); o = f*max(0, min(1, (rr-250)/40))*(.55+.45*math.sin(i*.68-9*t))
        q += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rr:.0f}" ry="{rr:.0f}" fill="none" stroke="#c49a36" stroke-width="{2+(i%4)}" opacity="{max(0, o):.2f}"/>'
    q += el(x, y, r, r, teinte(R, '#dcbd72', f)) + el(x, y, r*.895, r*.895, teinte(R, '#c49a36', f)) + el(x, y, r*.8, r*.8, teinte(R, '#f6e8cb', f))
    m = 1-sort(46.55, 47.35, t)
    dd = 1+.5*math.sin(5.2*t)                                # la ville se dédouble
    for i, c in ((20, 2), (21, 1), (22, 0)):
        mv(z[i], f'translate({-c*14*(dd-1)*f:.1f} {-c*12*(dd-1)*f+900*m:.1f})'); q += g('', S(z[i]), 1 if i == 22 else f)
    for j, i in enumerate((24, 25)): mv(z[i], f'translate({7*math.sin(1.5*t+j):.1f} 0)')
    q += suite(z[23:27])
    for j, i in enumerate(range(27, 31)):
        P = [(15*math.sin(h*5.5+2.4*t+j)-26*math.sin(h*3.2), 919-624*h) for h in np.linspace(0, 1, 18)]
        q += g(f'translate({(127, 230, 709, 854)[j]} 0)', tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in P), '#dcbd72', 5, .6*f))
    s = FOND(INK) + g('translate(-45 -6) rotate(-2) scale(1.055)', q)
    # ses paupières : il se réveille, puis elles retombent
    o = min(rampe(46.36, 46.86, t), 1-rampe(48.92, 49.12, t), 1-.62*math.exp(-((t-48.05)/.10)**2)); h = 760*o
    return s + p(f'M-20 -20H1100V{700-h:.0f}Q540 {700-h*1.35:.0f} -20 {700-h:.0f}Z', INK) + p(f'M-20 1420H1100V{700+h:.0f}Q540 {700+h*1.35:.0f} -20 {700+h:.0f}Z', INK)


def fievre(a, t):
    """Vision trouble : flou et image double qui battent comme un pouls."""
    k = rampe(47.40, 47.75, t)*(t < 49.14)
    if k <= 0: return a
    b = k*(.5+.5*math.sin(2*math.pi*1.55*(t-47.45)))**1.5; d = int(30*b)
    u = cv2.warpAffine(a, np.float32([[1, 0, d], [0, 1, -d//3]]), (W, H), borderMode=cv2.BORDER_REPLICATE); v = cv2.warpAffine(a, np.float32([[1, 0, -d], [0, 1, d//4]]), (W, H), borderMode=cv2.BORDER_REPLICATE)
    m = cv2.addWeighted(u, .5, v, .5, 0); n = cv2.addWeighted(a, 1-.62*k, m, .62*k, 0)
    return cv2.GaussianBlur(n, (0, 0), .4+5.5*b) if b > .04 else n


# ------------------------------------------------------------ 22 : les menottes restent ouvertes
def cuffs(): return suite(arbre(22)[6:17])


def plan22(t, seul=False):
    z = arbre(22); q = sort(49.42, 49.92, t)
    s = suite(z[0:6])
    for i in range(3):                                       # la vapeur du café
        P = [(905+i*34-30+(10+34*h)*math.sin(4.5*h-1.9*t+i*1.7), 120-230*h) for h in np.linspace(0, 1, 14)]
        s += tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P), CREAM, 9-2*i, .34)
    rot = 34*(1-q)+amorti(t-49.92, 2.2, 7, 26)
    s += g(f'translate({620*(1-q):.1f} {900*(1-q):.1f}) rotate({rot:.2f} 520 640)', cuffs()) if not seul else ''
    o = rampe(49.14, 49.42, t); h = 760*o
    if o < 1: s += p(f'M-20 -20H1100V{700-h:.0f}Q540 {700-h*1.35:.0f} -20 {700-h:.0f}Z', INK) + p(f'M-20 1420H1100V{700+h:.0f}Q540 {700+h*1.35:.0f} -20 {700+h:.0f}Z', INK)
    return s


# ------------------------------------------------------------ 22 → 23 → 24 : fer, fumée, lune
ASSIS = [(-54, 0, 1), (-46, -52), (-30, -66), (-6, -70), (-8, -104), (2, -128), (8, -134, 1), (-2, -146), (0, -164), (14, -170), (27, -160), (26, -142), (19, -132, 1), (32, -118), (34, -84), (28, -44), (-4, -42), (-28, -40), (-34, 0, 1)]
TASSE = [(-54, 0, 1), (-46, -52), (-30, -66), (-14, -68), (-26, -88), (-26, -106), (-28, -108, 1), (-42, -106), (-54, -94), (-52, -78), (-38, -72), (-20, -80), (-10, -96, 1), (14, -108), (32, -82), (28, -44), (-4, -42), (-28, -40), (-34, 0, 1)]


def fumee23(t, o):
    d = lambda i: 9*math.sin(1.3*t+i*1.9); f = lambda q, w: tr(q, CREAM, w, .92*o); s = ''
    s += g(f'translate({d(0):.1f} {d(1)*.6:.1f})', f('M604 486C640 440 560 420 548 380', 13) + f('M548 380C500 250 640 210 716 290C780 372 716 500 622 500', 27))
    for i, (x, y, q) in enumerate([(752, 418, 20), (788, 446, 62), (818, 484, 24), (850, 516, 58)]):
        s += g(f'translate({x+d(i*.4):.1f} {y+d(1+i*.4)*.6:.1f}) rotate({q})', el(0, 0, 25, 13, 'none', CREAM, 10, .92*o))
    return s + g(f'translate({d(2):.1f} {d(3)*.6:.1f})', f('M872 548C838 660 924 730 996 686C1062 640 1048 530 966 516', 27) + f('M966 516C930 508 960 440 990 400C1020 350 960 290 984 220C1004 160 960 90 976 -20', 9))


def plan23(t):
    L(23, 0); s = L(23, 0, 1) + p('M-10 1118H1100V1400H-10Z', INK) + p('M-10 0H1100V125L-10 687Z', INK, op=.81)
    e = sort(50.86, 51.55, t); rit = 7*abs(math.sin((t-51.75)*17))*rampe(51.75, 51.9, t)*(1-rampe(52.35, 52.55, t))
    parle = 3*math.sin(t*13)*(rampe(51.0, 51.1, t)-rampe(51.6, 51.7, t)); gr = 1+.055*rampe(51.4, 53.9, t)
    J = p('M-20 1430V313Q144 176 311 243Q456 298 446 463L488 509L463 529L470 551Q430 566 390 535Q405 568 464 577Q465 648 380 649L356 700Q560 780 604 1000L618 1130V1430Z', INK, op=.93) + p('M472 548L596 494L601 506L477 561Z', CREAM) + el(600, 499, 12+2*math.sin(7*t), 12+2*math.sin(7*t), ROUGE)
    s += clip('M-20 -20H1100V1119H-20Z', g(f'translate({-700*(1-e):.1f} {-rit+parle*.4:.1f}) translate(0 1120) scale({gr:.4f}) translate(0 -1120)', J))
    k = rampe(53.80, 54.34, t); s += fumee23(t, rampe(51.10, 51.45, t)*(1-rampe(53.80, 54.12, t)))
    x, y = 872, 1120; s += p(f'M{x-250} 1120L{x+90} 1120L{x+240} 1400H{x-420}Z', NOIX)
    c = rampe(53.26, 53.52, t); F = [tuple(mix(a, b, c) for a, b in zip(u[:2], v[:2]))+((1,) if len(u) > 2 else ()) for u, v in zip(ASSIS, TASSE)]
    s += g(f'translate({x} {y})', tr('M34 -96V0M-22 -48V0M-22 -48H34', INK, 7) + p(poly(lissage(F, 8)), INK))
    if k > 0: s += S(RP.puffs(*RP.MOON, k))
    return s


def plan2223(t):
    """Le fer des menottes devient la fumée du juge."""
    k = rampe(50.62, 51.18, t); a = (255, 676); b = (789, 584); a2 = (640, 368); b2 = (958, 612)
    e1, e2 = math.dist(a, b), math.dist(a2, b2); an = math.degrees(math.atan2(b2[1]-a2[1], b2[0]-a2[0])-math.atan2(b[1]-a[1], b[0]-a[0]))
    x, y = mix(a[0], a2[0], k), mix(a[1], a2[1], k)
    s = plan22(t, True) + g('', plan23(t), rampe(50.62, 51.02, t))
    return s + g(f'translate({x:.1f} {y:.1f}) rotate({an*k:.2f}) scale({mix(1, e2/e1, k):.4f}) translate({-a[0]} {-a[1]})', cuffs(), 1-rampe(50.98, 51.24, t))


# ------------------------------------------------------------ 24 : la confidence ; la lune devient le miroir
def plan24(t):
    z = arbre(24)
    for i in range(8, 63): mv(z[i], f'translate({13*math.sin(1.7*t+i*.9):.1f} 0)')
    pers = z[82]; fl = 1+.16*math.sin(15*t)*math.sin(6.1*t)
    mv(pers[5], f'translate(532 823) scale({1+.1*math.sin(9*t):.3f} {fl:.3f}) translate(-532 -823)')
    s = suite(z[0:6])
    u = rampe(54.34, 55.15, t)
    if u < 1: s += S(RP.puffs(*RP.MOON, 1, u))
    s += suite(z[6:82]) + el(537, 830, 150, 150, SABLE, op=.10+.04*math.sin(11*t)) + S(pers)
    return s


CADRE25 = lambda: suite(arbre(25)[3:5])
def plan2425(t):
    k = rampe(57.98, 58.72, t); e = math.exp(math.log(3.2)*k)
    s = g(f'translate({mix(627, 567, k):.1f} {mix(387, 628, k):.1f}) scale({e:.4f}) translate(-627 -387)', plan24(t))
    w = rampe(58.34, 58.72, t)
    s += g('', suite(arbre(25)[0:3]) + g(f'translate(0 {420*(1-sort(58.4, 58.95, t)):.0f})', suite(arbre(25)[11:13])), w)
    rx, ry = mix(123, 354, k), mix(123, 493, k); x, y = mix(627, 567, k), mix(387, 628, k)
    s += g('', el(x, y, rx+60, ry+61, INK, '#dcbd72', 7) + el(x, y, rx+32, ry+35, '#463330', '#c49a36', 11), rampe(58.30, 58.62, t))
    s += el(x, y, rx, ry, teinte('#f6e8cb', '#dcbd72', k), INK, 8*k+.01)
    s += g(f'translate(0 {420*(1-sort(58.4, 58.95, t)):.0f})', suite(arbre(25)[11:13]), w) if k > .5 else ''
    return s


# ------------------------------------------------------------ 25 et 26a : le reflet ment, puis le miroir cède
FISS = [[(689, 172), (547, 371), (598, 424), (493, 636), (564, 734), (416, 1052)], [(547, 371), (440, 350), (365, 367), (287, 330)], [(493, 636), (424, 692), (337, 673), (248, 794)]]
def trace(P, k):
    l = [math.dist(a, b) for a, b in zip(P, P[1:])]; r = k*sum(l); o = [P[0]]
    for a, b, d in zip(P, P[1:], l):
        if r <= 0: break
        f = min(1, r/d); o.append((a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f)); r -= d
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in o)


CHAPEAU = lambda: ''.join(S(x) for x in list(arbre(25)[13])[1:])
def reflet(t):
    """« une créature tremblante » : son chapeau, qui tremble ; « le droit » : le bicorne de Napoléon."""
    tb = rampe(61.05, 61.3, t)*(1-rampe(62.1, 62.35, t)); dx, dy = 9*tb*math.sin(t*61), 5*tb*math.sin(t*47+1)
    k = rampe(62.36, 62.66, t); s = ''
    if k < 1: s += g(f'translate({572+dx:.1f} {672+dy:.1f}) rotate({3+2.2*tb*math.sin(t*39):.2f}) scale({.98*(1-.10*k):.3f} {.98*(1-.55*k):.3f})', CHAPEAU(), 1-k)
    if k > 0: s += g(f'translate(576 668) scale({.72+.28*k:.3f} {.35+.65*k:.3f}) translate(-576 -668)', REFLET(), k)
    return s


VERRE = 'M213 628A354 493 0 1 1 921 628A354 493 0 1 1 213 628Z'
def plan25(t):
    s = suite(arbre(25)[0:8]); s += clip(VERRE, reflet(t))
    q = rampe(62.30, 62.86, t); x = -500+1500*q
    if 0 < q < 1: s += clip(VERRE, p(f'M{x} 0H{x+120}L{x-220} 1300H{x-340}Z', '#fffaf0', op=.75))
    for i, P in enumerate(FISS):
        k = rampe(63.00+.16*i, 63.52+.10*i, t)
        if k > 0: d = trace(P, k); s += tr(d, INK, 13) + g('translate(5 1)', tr(d, CREAM, 4))
    s += suite(arbre(25)[11:13]) + S(arbre(25)[13])
    return s


def plan26a(t):
    u = t-63.72; n = rampe(63.72, 64.15, t)
    s = suite(arbre(25)[0:3]) + FOND(INK, n) + CADRE25() + el(567, 628, 354, 493, R) + clip(VERRE, p('M-10 -10H1100V250L-10 860Z', INK, op=.5))
    fin = 1-rampe(64.72, 65.05, t); s = g('', s, 1) + FOND(INK, 1-fin)
    s += g('', suite(arbre(25)[11:13]), 1-rampe(63.9, 64.3, t))
    hx = max(0, u-.1); s += g(f'translate({-900*hx*hx:.0f} {1500*hx*hx:.0f}) rotate({-120*hx:.1f} 494 1102)', S(arbre(25)[13]))
    corps = suite(arbre(25)[5:8]) + reflet(63.7)
    for i, (d, (dx, dy), a, (cx, cy)) in enumerate(Q.MORCEAUX):
        v = max(0, u-(.42, .02, .14, .30, .08)[i]); ch = 2100*v*v; lat = dx*2.6*v; ro = a*3.4*v
        if ch < 1700: s += g(f'translate({lat+14:.1f} {ch+16:.1f}) rotate({ro:.1f} {cx} {cy})', clip(VERRE, clip(d, FOND(INK))), .5*min(1, v*6)) + g(f'translate({lat:.1f} {ch:.1f}) rotate({ro:.1f} {cx} {cy})', clip(d, clip(VERRE, corps)))
    r = random.Random(5)
    for i in range(16):
        x, y, vx, vy, an = r.uniform(250, 880), r.uniform(200, 900), r.uniform(-420, 420), r.uniform(-500, 100), r.uniform(0, 360); v = max(0, u-.05)
        if v > 0: s += g(f'translate({x+vx*v:.0f} {y+vy*v+2000*v*v:.0f}) rotate({an+500*v:.0f}) scale({r.uniform(.5, 1.2):.2f})', p('M-24 14L6 -34L30 20Z', SABLE))
    return s


# ------------------------------------------------------------ 26b : c'est son œil
ECLAT = 'M140 283Q340 376 548 352L508 446L566 536L520 640Q360 690 167 922Q60 631 140 283Z'
def plan26b(t):
    L(1, 0); z = list(copy.deepcopy(_c[1])); s = suite(x for x in z[:140] if not x.get('filter'))
    a = z[144]; o = list(next(x for x in a if x.tag == 'g'))
    ouv = rampe(65.98, 66.16, t)*(1-rampe(66.70, 66.92, t)); k = max(.03, ouv)
    for i in range(4, 9): mv(o[i], f'translate(0 {590*(1-k):.1f}) scale(1 {k:.3f})')
    mv(o[3], f'translate({0} {14*(1-ouv):.1f})')
    c = min(1, max(0, (t-65.10)/.24)); y = -1250*(1-c*c) - 26*abs(math.sin(max(0, t-65.34)*17))*math.exp(-max(0, t-65.34)*9); ro = -28*(1-c)
    s += g(f'translate(26 {30-y*.25:.0f}) rotate(13 778 536)', p(ECLAT, INK), .3+.7*c)
    s += g(f'translate(0 {y:.1f}) rotate({ro:.1f} 330 560)', g('rotate(13 778 536)', clip(ECLAT, p('M0 200H700V1000H0Z', '#f6f0e4') + suite(o[1:10]))))
    for i, q in enumerate(['M752 190L934 150L1010 262L880 330Z', 'M760 470L842 520L770 590Z', 'M250 1010L372 960L350 1096Z', 'M870 860L960 900L884 960Z']):
        v = min(1, max(0, (t-65.16-.07*i)/.24)); yy = -1300*(1-v*v)
        s += g(f'translate(16 {20+yy:.0f})', p(q, INK)) + g(f'translate(0 {yy:.0f})', p(q, '#f6f0e4') + (p('M250 1010L372 960L310 1056Z', '#c9a227') if i == 2 else ''))
    d = amorti(t-65.34, 13, 13, 58)
    s = g(f'translate({d:.1f} {-d*.6:.1f}) translate(540 680) scale(1.02) translate(-540 -680)', s)
    return s + FOND(INK, 1-rampe(65.04, 65.24, t)) + FOND(INK, rampe(67.12, 67.50, t))


# ------------------------------------------------------------ 27a : à tous
FONDF = [(-20, 640, 190, 'melon'), (110, 610, 190, 'fichu'), (232, 588, 190, 'haut'), (352, 616, 190, 'nu'), (470, 580, 195, 'casquette'), (596, 596, 190, 'haut'), (716, 624, 190, 'fichu'), (836, 584, 190, 'melon'), (960, 612, 190, 'haut'), (1070, 600, 200, 'nu')]
FRONT = [(30, 740, 250, 'haut'), (190, 772, 240, 'fichu'), (344, 730, 250, 'melon'), (500, 780, 236, 'fichu'), (640, 736, 250, 'haut'), (796, 768, 240, 'casquette'), (944, 726, 250, 'melon'), (1086, 770, 240, 'fichu')]


def foule(t, t0=67.75):
    s = ''
    for i, (x, y, k, q) in enumerate(FONDF): s += g(f'translate(0 {620*(1-sort(t0+.03*i, t0+.95+.03*i, t))+3*math.sin(1.2*t+i*2):.1f})', C.buste(x, y, k, q, 1.2*math.sin(.9*t+i), BX) + p(f'M{x-96} {y+150}H{x+96}V1400H{x-96}Z', BX))
    for i, (x, y, k, q) in enumerate(FRONT): s += g(f'translate(0 {700*(1-sort(t0+.35+.04*((i*3) % 8), t0+1.35+.04*((i*3) % 8), t))+3*math.sin(1.1*t+i*1.7):.1f})', C.buste(x, y, k, q, 1.0*math.sin(.8*t+i*2)) + p(f'M{x-126} {y+200}H{x+126}V1500H{x-126}Z', INK))
    return s


def plan27a(t):
    k = sort(67.52, 68.7, t); s = FOND(OCRE) + el(540, 470+520*(1-k), 430, 430, ROUGE) + foule(t)
    s += p('M-10 1000H1100V1400H-10Z', INK); w = sort(68.2, 69.2, t)
    s += p(f'M{540-32*w:.1f} 1010H{540+32*w:.1f}L{540+320*w:.1f} 1400H{540-320*w:.1f}Z', OCRE)
    s += p('M526 1206L554 1206L640 1400H440Z', INK, op=w) + g('translate(540 1210)', p(poly([(u*150, -v*150) for u, v in lissage(HOMME)]), INK), w)
    return s + FOND(INK, 1-rampe(67.50, 67.86, t))


# ------------------------------------------------------------ 27b : il s'agenouille et embrasse la terre
DEBOUT = [(602, 1012, 1), (630, 962), (632, 838), (610, 806), (616, 690), (604, 648), (620, 566), (640, 502), (616, 488), (600, 456, 1), (616, 412), (660, 382), (706, 416), (700, 480), (750, 532), (772, 640), (768, 742), (778, 832), (722, 866), (716, 968), (726, 1012, 1)]
GENOUX = [(616, 1012, 1), (612, 982), (622, 944), (616, 902), (630, 806), (606, 770), (632, 694), (654, 632), (630, 620), (612, 588, 1), (628, 544), (672, 514), (720, 548), (712, 612), (764, 662), (790, 770), (806, 882), (856, 928), (902, 948), (962, 962), (980, 1012, 1)]
TERRE = [(130, 1012, 1), (150, 988), (214, 974), (268, 976), (258, 962), (254, 952), (254, 942), (256, 930), (258, 918), (264, 900), (286, 872), (344, 852), (398, 872), (430, 878), (520, 786), (742, 700), (900, 772), (934, 910), (968, 934), (984, 972), (978, 1012, 1)]
def pose(a, b, k): return [tuple(mix(x, y, k) for x, y in zip(u[:2], v[:2]))+((1,) if len(u) > 2 and len(v) > 2 else ()) for u, v in zip(a, b)]


def plan27b(t):
    v = rampe(70.08, 70.92, t)                               # les couleurs s'échangent, la foule s'affaisse et devient le sol
    ciel, sol = teinte(OCRE, ROUGE, v), teinte(ROUGE, OCRE, v); x, y, r = mix(540, 448, v), mix(470, 640, v), mix(430, 392, v)
    fin = rampe(73.60, 74.16, t)
    s = FOND(ciel) + (el(x, y, r, r, sol) if fin == 0 else '') + p(f'M-10 -10H1100V{mix(-400, 60, v):.0f}L-10 {mix(-200, 560, v):.0f}Z', INK, op=.5*v)
    m = 1-sort(70.5, 71.3, t)
    s += g(f'translate(0 {460*m:.0f})', A.ville(985, .52, col=BX, graine=5) + g('translate(812 -60)', p('M70 1080V800Q70 706 176 694Q282 706 282 800V1080Z', BX) + p('M158 700V664H194V700ZM168 668V624H146V608H168V576H184V608H206V624H184V668Z', BX)))
    if v < 1: s += g(f'translate(0 {760*v**1.2:.0f})', foule(t)+p('M-10 1000H1100V1500H-10Z', INK)) + p('M508 1010H572L860 1400H220Z', OCRE, op=1-rampe(70.08, 70.4, t))
    a, b = rampe(71.80, 72.36, t), rampe(72.56, 73.30, t); e = sort(70.32, 71.10, t)
    P = pose(DEBOUT, GENOUX, a) if b == 0 else pose(GENOUX, TERRE, b)
    res = 3*math.sin(1.6*t)*(1-a)
    corps = p(poly([(X+res*(1012-Y)/640, Y) for X, Y in lissage(P)]), INK)
    c = rampe(73.12, 73.34, t)
    if c > 0: corps += g('', p('M514 1004L566 928Q610 946 664 934Q676 976 668 1004Z', OCRE) + p('M412 1004Q440 976 436 934L492 926L470 1004Z', OCRE), c)
    s += g(f'translate({540+(660-540)*e-660:.1f} {mix(1210, 1012, e)-1012:.1f}) translate(660 1012) scale({mix(.235, 1, e):.4f}) translate(-660 -1012)', corps)
    if t < 70.9: s = s
    s += p(f'M-10 {mix(1400, 1004, sort(70.08, 70.95, t)):.0f}H1100V1400H-10Z', INK)
    n = rampe(70.95, 71.5, t); q = ''; ys = [1040, 1072, 1116, 1176, 1256, 1366]
    for i, yy in enumerate(ys):
        q += tr(f'M-10 {yy}H1100', NOIX, 3+i*.6)
        if i+1 < len(ys):
            for j in range(-9, 10):
                h = lambda T: 540+(j+(i % 2)*.5)*(T-930)*1.05
                q += tr(f'M{h(yy):.0f} {yy}L{h(ys[i+1]):.0f} {ys[i+1]}', NOIX, 3+i*.6)
    return s + g('', q, n)


# ------------------------------------------------------------ 27b → 28 : le soleil devient le cachet de cire
XS, YS = 48+203*math.cos(math.radians(-9))-881*math.sin(math.radians(-9)), 230+203*math.sin(math.radians(-9))+881*math.cos(math.radians(-9))
def plan28(t, cachet=True):
    z = arbre(28); u = t-74.36; f = min(1, max(0, u/.92)); pts = []
    if not cachet:
        for i in (14, 15, 16): z[5][i].set('opacity', '0')
    for a, h, b in [((368, 871), (536, 658), (430, 850)), ((430, 850), (324, 1042), (469, 827)), ((469, 827), (454, 909), (514, 826)), ((514, 826), (485, 908), (572, 842)), ((572, 842), (592, 844), (612, 845))]:
        for w in np.linspace(0, 1, 18): pts.append([(1-w)**2*x+2*w*(1-w)*y+w*w*r for x, y, r in zip(a, h, b)])
    part = pts[:1+int(f*89)]; z[5][18].set('d', 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in part))
    if u <= 0: z[5][18].set('opacity', '0')
    x, y = part[-1]; a = math.radians(-9); X = 48+x*math.cos(a)-y*math.sin(a); Y = 230+x*math.sin(a)+y*math.cos(a)
    e = 1-sort(73.95, 74.36, t); o = sort(75.32, 75.7, t)
    pl = g(f'translate({X-789+620*(e+o):.1f} {Y-968-560*(e+o):.1f}) rotate({4*math.sin(t*9)*(0 < f < 1):.2f} 789 968)', S(z[6]))
    return suite(z[0:6]) + suite(z[8:10]) + pl


def plan2728(t):
    k = rampe(73.62, 74.14, t)
    s = plan27b(t) if k < 1 else ''
    s += g(f'translate(0 {1500*(1-sort(73.62, 74.10, t)):.0f})', plan28(t, False))
    r = mix(392, 89, k); x, y = mix(448, XS, k), mix(640, YS, k); i = amorti(t-74.14, .10, 11, 34)
    s += el(x, y, r*(1+i), r*(1+i), teinte(OCRE, R, k)) + g('', el(x, y, r*.785, r*.78, 'none', CREAM, 4) + el(x, y, r*.53, r*.51, 'none', '#c49a36', 5), rampe(73.98, 74.14, t))
    return s


# ------------------------------------------------------------ 28 → 29 : la feuille devient la neige
def plan29(t, ciel=True):
    z = arbre(29); v = sort(75.62, 76.35, t)
    s = (suite(z[0:1]) + el(359, 379+240*(1-v), 243, 243, '#f6e8cb') if ciel else '') + g(f'translate(0 {190*(1-v):.0f})', suite(z[2:68]))
    s += suite(z[68:152])
    b = sort(75.5, 75.95, t); pl = suite(z[152:154]) + ''.join(g('', S(x), rampe(75.66+.075*i, 75.72+.075*i, t)) for i, x in enumerate(z[154:162]))
    s += g(f'translate({-260*(1-b):.0f} 0)', pl)
    # lui devant, à pas lents ; elle le suit
    grp = z[163]; h, f = S(grp[0])+S(grp[1]), S(grp[2]); lent = t-75.6
    dx, dy = -30*lent, 11.5*lent; pas = lambda q: 1.7*abs(math.sin(q))
    e = sort(76.7, 77.9, t); omb = lambda X, Y: p(f'M{X} {Y}L{X+207} {Y+83}L{X+24} {Y}Z', BRUN, op=.42)
    X0, Y0 = 640+dx, 770+dy; s += omb(X0, Y0) + g(f'translate({X0:.1f} {Y0-pas(t*4.2):.1f}) rotate({1.4*math.sin(t*4.2):.2f})', h)
    X1, Y1 = X0+75+mix(230, 78, e), Y0-24+mix(-74, -6, e); o = rampe(76.62, 76.95, t)
    s += g('', omb(X1-92, Y1+22) + g(f'translate({X1:.1f} {Y1-pas(t*4.6+1):.1f}) rotate({1.3*math.sin(t*4.6+1):.2f})', f), o)
    r = random.Random(9)
    for i in range(46):                                      # la neige tombe, à peine
        a, c, w = r.uniform(0, 1), r.uniform(0, 1080), r.uniform(4, 9); y = (a*620+(38+w*5)*(t-75)) % 620-20
        s += el(c+14*math.sin(t*.9+i), y, w*.6, w*.6, '#fffaf0', op=.85*min(1, (620-y)/120))
    return s


def plan2829(t):
    k = rampe(75.12, 75.72, t); e = math.exp(math.log(4.6)*k)
    s = g(f'translate({mix(420, 540, k):.1f} {mix(500, 680, k):.1f}) scale({e:.3f}) translate(-420 -500)', plan28(t))
    s += FOND('#f6e8cb', rampe(75.30, 75.58, t))
    return s + g('', plan29(t), rampe(75.52, 75.80, t))


# ------------------------------------------------------------ 29 → 30 : la neige s'en va, le soleil rougit
VOL30 = [(250, 150, .7), (372, 206, .85), (520, 118, .52), (600, 178, .44)]
def plan30(t, soleil=(507, 524, 362, 363), seul=False):
    z = arbre(30); w = lambda i: 14*math.sin(1.6*t+i*.71)
    for i in range(167, 685):
        if re.match(r'M-?[\d.]+ [\d.]+h', z[i].get('d') or ''): mv(z[i], f'translate({w(i):.1f} 0)')
    for i in range(686, 787): z[i].set('transform', z[i].get('transform')+f' rotate({2.2*math.sin(1.3*t+i*.5):.2f})')
    n = rampe(80.9, 82.3, t); mv(z[787], f'rotate({7.5*n:.2f} 400 1140) translate({10*n:.1f} {6*n:.1f})')   # il se penche vers elle
    mv(z[788], f'rotate({-1.6*n:.2f} 638 1130)')
    return (suite(z[0:1]) + (el(*soleil, R) if soleil else '') + vol(t, VOL30, 78.6, 20, 1.4) if not seul else '') + suite(z[6:])


def plan2930(t):
    k = rampe(78.20, 79.20, t); v = sort(78.32, 79.42, t); s = FOND(SABLE)
    s += el(mix(359, 507, k), mix(379, 524, k), mix(243, 362, k), mix(243, 363, k), teinte('#f6e8cb', R, rampe(78.3, 78.95, t))) + vol(t, VOL30, 78.6, 20, 1.4)
    if k < 1: s += g(f'translate(0 {1150*k**1.3:.0f})', plan29(t, False))
    return s + g(f'translate(0 {860*(1-v):.0f})', plan30(t, seul=True))


# ------------------------------------------------------------ 30 → 31 : le soleil devient la cocarde
an = math.radians(-13.6); XC, YC = 752+.92*(76*math.cos(an)+26*math.sin(an)), 1086+.92*(76*math.sin(an)-26*math.cos(an))
SANS = g('', p(poly(lissage(CORPS)), INK) + tr('M-262 8C-206 -36 -150 -92 -74 -122C-26 -138 26 -138 74 -122C150 -92 206 -36 262 8', OCRE, 5, .75) + tr('M52 -126L70 -34', OCRE, 11))
def plan31(t, cocarde=True):
    d = sort(82.9, 83.9, t); f = rampe(85.5, 87.5, t); q = 1-rampe(86.7, 87.7, t)
    s = L(31, 0, 1)
    # son ombre recule et s'efface ; il ne reste que le chapeau
    s += g('', profil(520-26*math.sin(.5*(t-83))-150*f, 300+26*f, 4.9), .81*q)
    s += p(f'M-30 -30H1140V{240+150*f:.0f}L-30 {848+150*f:.0f}Z', INK, op=.74) + L(31, 4, 5)
    return s + g('translate(752 1086) rotate(-13.6) scale(.92)', bicorne() if cocarde else SANS)


def plan3031(t):
    k = rampe(82.62, 83.26, t); x, y, r = mix(507, XC, k), mix(524, YC, k), mix(362, 29*.92, k**.8)
    s = plan30(t, soleil=(x, y, r, r)) if k < 1 else ''
    w = rampe(82.62, 83.02, t); f = plan31(t, k >= 1); s += g('', f, w) if w < 1 else f
    o = rampe(82.62, 82.86, t)*(1-rampe(83.26, 83.32, t))
    return s + g('', el(x, y, r, r, R) + el(x, y, r*19/29, r*19/29, CREAM, op=rampe(82.86, 83.1, t)) + el(x, y, r*9/29, r*9/29, INK, op=rampe(82.9, 83.14, t)), o)


def dessin(t):
    if t < 46.34: return plan20(min(t, 46.05)) + FOND(INK, rampe(46.02, 46.32, t))
    if t < 49.14: return plan21(t)
    if t < 50.62: return plan22(t)
    if t < 51.26: return plan2223(t)
    if t < 54.34: return plan23(t)
    if t < 57.98: return plan24(t)
    if t < 58.96: return plan2425(t) + (g('', clip(VERRE, reflet(t)) + S(arbre(25)[13]), rampe(58.7, 58.92, t)) if t > 58.7 else '')
    if t < 63.72: return plan25(t)
    if t < 65.06: return plan26a(t)
    if t < 67.50: return plan26b(t)
    if t < 70.08: return plan27a(t)
    if t < 73.62: return plan27b(t)
    if t < 74.36: return plan2728(t)
    if t < 75.12: return plan28(t)
    if t < 75.80: return plan2829(t)
    if t < 78.20: return plan29(t)
    if t < 79.42: return plan2930(t)
    if t < 82.62: return plan30(t)
    if t < 83.34: return plan3031(t)
    return plan31(t)


def image(i):
    t = i/FPS
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{dessin(t)}</svg>'
    im = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB'))
    Image.fromarray(matiere(fievre(im, t), i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    a, b = map(float, sys.argv[1:3]) if len(sys.argv) > 2 else (DEBUT, FIN)
    ids = [round(float(x)*FPS) for x in sys.argv[3:]] or list(range(round(a*FPS), round(b*FPS)))
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, ids, chunksize=4))
