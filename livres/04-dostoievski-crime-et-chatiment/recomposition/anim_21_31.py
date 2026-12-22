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
from anim_11_20 import plan20, amorti, marcheur, PAS
from personnages import bicorne, profil, CORPS
from harmonise import REFLET
from matiere import matiere
sys.path.append(str(ICI.parent/'essais'))
import raccords_prototypes as RP

DEBUT, FIN = 46.0, 88.0
OUT = Path('out/anim-21-31')
OUT = Path(__import__('os').environ.get('SORTIE', OUT))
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


# ------------------------------------------------------------ 22 et 23 : une seule pièce. La porte est ouverte, il ne part pas
FX, FY = 642, 582; EX, EY = 600, 499                        # la tête de l'allumette ; le bout de la cigarette
def flamme(t, x, y, k):
    """Trois aplats qui dansent ; k : taille."""
    v = lambda a, b: a*math.sin(9.1*t+b)+.6*a*math.sin(14.7*t+2*b); q = ''
    for c, l, h, d in ((ROUGE, 150, 520, 0), ('#d9932b', 104, 372, 1.1), ('#f6e8cb', 58, 216, 2.2)):
        px = v(20, d); q += p(f'M0 18C{-l*.75:.1f} 18 {-l+v(5, d):.1f} {-h*.20:.1f} {-l*.86+v(8, d+1):.1f} {-h*.40:.1f}C{-l*.66:.1f} {-h*.64:.1f} {-l*.10+px*.4:.1f} {-h*.70:.1f} {px:.1f} {-h+v(14, d):.1f}C{l*.26+px*.5:.1f} {-h*.74:.1f} {l*.92+v(8, d+2):.1f} {-h*.60:.1f} {l*.90:.1f} {-h*.32:.1f}C{l*.88:.1f} {-h*.10:.1f} {l*.66:.1f} 18 0 18Z', c)
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', q)


def porte(k, jour=1):
    """La porte de la pièce, derrière lui. k : 0 = fermée, 1 = grande ouverte ; jour : 0 = on ne voit que la fente ; cadre rouge, comme au bout du couloir du 03."""
    c = lambda v: teinte('#241e21', v, jour); x0, x1, h = 782, 992, 688; w = (x1-x0)*(1-.84*k); y = 26*math.sin(math.pi/2*k)
    s_ = p(f'M{x0-30} 1121V{h-32}H{x1+30}V1121H{x1}V{h}H{x0}V1121Z', c(ROUGE)) + tr(f'M{x0-16} 1121V{h-17}H{x1+16}V1121', c('#dcbd72'), 4) + p(f'M{x0} {h}H{x1}V1121H{x0}Z', '#f6e8cb')
    return s_ + p(f'M{x1} {h}L{x1-w:.1f} {h+y:.1f}V{1121-y*.6:.1f}L{x1} 1121Z', c(NOIX)) + el(x1-w+min(16, w*.3), 912, 6*(1-.5*k), 7, c('#c49a36')) + tr(f'M{x0} 1121V{h}H{x1}V1121', INK, 7)


def bras(t):
    """Sa main approche l'allumette, puis redescend et se perd dans son ombre."""
    a = 26*(1-sort(49.16, 49.46, t)); v = rampe(50.44, 50.92, t); k = sort(49.20, 49.50, t)*(1+.12*math.exp(-((t-49.40)/.09)**2))*(1-rampe(50.28, 50.46, t))
    m = tr('M392 978L612 690', INK, 92) + el(622, 676, 52, 46, INK) + tr(f'M{FX} {FY}L618 668', teinte('#c49a36', '#241e21', rampe(50.32, 50.48, t)), 9)
    return g(f'translate({-440*v:.0f} {400*v:.0f}) rotate({a:.1f} 392 978)', m + (flamme(t, FX, FY+4, .44*k) if k > .02 else '')), k


# ------------------------------------------------------------ 22 → 23 → 24 : feu, fumée, lune
ASSIS = [(-54, 0, 1), (-46, -52), (-30, -66), (-6, -70), (-8, -104), (2, -128), (8, -134, 1), (-2, -146), (0, -164), (14, -170), (27, -160), (26, -142), (19, -132, 1), (32, -118), (34, -84), (28, -44), (-4, -42), (-28, -40), (-34, 0, 1)]
TASSE = [(-54, 0, 1), (-46, -52), (-30, -66), (-14, -68), (-26, -88), (-26, -106), (-28, -108, 1), (-42, -106), (-54, -94), (-52, -78), (-38, -72), (-20, -80), (-10, -96, 1), (14, -108), (32, -82), (28, -44), (-4, -42), (-28, -40), (-34, 0, 1)]


MX, MY, MR = RP.MOON
def fumee(t):
    """La fumée monte de la braise ; à la fin elle s'enroule sur elle-même, et c'est la lune."""
    pousse = sort(50.56, 51.55, t); rond = rampe(53.50, 54.06, t); plein = rampe(53.98, 54.24, t)
    if plein >= 1: return el(MX, MY, MR, MR, '#f6e8cb')
    if rond >= 1: om = mix(27, MR, plein); return el(MX, MY, MR-om/2, MR-om/2, 'none', '#f6e8cb', om)
    n = 170; h = np.linspace(0, 1, n)[:max(2, int(n*pousse))]
    phi = 2*math.pi*2.15*h**.85-3.1*(t-50.56); amp = h**1.15
    ax, ay = mix(118*amp, MR-13.5, rond), mix(34*amp, MR-13.5, rond)
    gr = 1+.055*rampe(51.6, 53.9, t); ex, ey = EX*gr, 1120-(1120-EY)*gr   # le pied suit la braise
    cx, cy = mix(ex+4+150*h**1.4-16*np.sin(.9*t)*h, MX, rond), mix(ey-10-640*h, MY, rond)
    X, Y = cx+ax*np.sin(phi), cy+ay*np.cos(phi)
    # au pied, elle part exactement de la braise
    larg = mix(5+25*np.sin(np.pi*np.clip(h, 0, 1)**.75)*(.42+.58*np.abs(np.cos(phi*.5+.6))), 27, rond)
    return ''.join(tr(f'M{X[i]:.1f} {Y[i]:.1f}L{X[i+1]:.1f} {Y[i+1]:.1f}', '#f6e8cb', round(float(larg[i]), 1)) for i in range(len(h)-1))


JUGE = lambda t, br=1: p('M-20 1430V313Q144 176 311 243Q456 298 446 463L488 509L463 529L470 551Q430 566 390 535Q405 568 464 577Q465 648 380 649L356 700Q560 780 604 1000L618 1130V1430Z', INK) + p('M472 548L596 494L601 506L477 561Z', teinte('#241e21', '#f6e8cb', rampe(49.18, 49.40, t))) + el(600, 499, (12+2*math.sin(7*t))*br, (12+2*math.sin(7*t))*br, ROUGE)


def plan23(t):
    """« Le juge » : une allumette éclaire son profil. « Ne l'arrête pas » : la porte s'ouvre, et l'homme reste assis."""
    L(23, 0); fin = t > 53; f = rampe(53.44, 53.98, t) if fin else 1-rampe(50.30, 50.82, t)
    o = rampe(49.98, 50.40, t)*(1-rampe(53.40, 53.74, t))
    s = L(23, 0, 1) + p('M-10 1118H1100V1400H-10Z', INK) + p('M-10 0H1100V125L-10 687Z', INK, op=.81)
    x, y = 872, 1120; s += p(f'M{x-250} 1120L{x+90} 1120L{x+240} 1400H{x-420}Z', NOIX)
    noir = p(f'M-10 -10H1100V{125+1400*f:.0f}L-10 {687+1400*f:.0f}Z', INK) if f > 0 else ''
    if not fin: s += noir
    main, k = bras(t) if t < 51.3 else ('', 0)
    if k > .02:                                              # la lueur de l'allumette, derrière son profil
        q = k*(1+.018*math.sin(8*t)+.012*math.sin(17*t)); s += clip('M-10 -10H1100V1119H-10Z', el(620, 470, 470*q, 470*q, '#3a1a20') + el(620, 470, 335*q, 335*q, BX))
    if t > 49.24:                                       # la lumière du dehors traverse le sol jusqu'à nous
        if o > 0: s += p(f'M782 1121H{782+210*o:.0f}L{782+240*o:.0f} 1400H{782-462*o:.0f}Z', '#dcbd72') + p('M846 1121H908L800 1400H610Z', INK, op=o)
        s += porte(o, max(.30*sort(49.24, 49.56, t), rampe(50.0, 50.40, t)))
    # lui : assis devant la porte ouverte ; il s'effondre sur « craque »
    c = rampe(53.26, 53.52, t); F = [tuple(mix(a, b, c) for a, b in zip(u[:2], v[:2]))+((1,) if len(u) > 2 else ()) for u, v in zip(ASSIS, TASSE)]
    s += g(f'translate({x} {y})', tr('M34 -96V0M-22 -48V0M-22 -48H34', INK, 7) + p(poly(lissage(F, 8)), INK))
    rit = 7*abs(math.sin((t-51.75)*17))*rampe(51.75, 51.9, t)*(1-rampe(52.35, 52.55, t))
    parle = 3*math.sin(t*13)*(rampe(51.4, 51.5, t)-rampe(51.6, 51.7, t)); gr = 1+.055*rampe(51.6, 53.9, t); br = rampe(50.14, 50.30, t)
    juge = JUGE(t, br if t < 50.6 else 1)
    if t < 49.5: juge = g('', juge, 1)
    s += clip('M-20 -20H1100V1119H-20Z', g(f'translate(0 {-rit+parle*.4:.1f}) translate(0 1120) scale({gr:.4f}) translate(0 -1120)', juge) + main)
    return s + (noir if fin else '')


def plan2324(t):
    """La fumée est devenue la lune ; la fenêtre s'ouvre autour d'elle, puis la bougie éclaire la pièce."""
    f = rampe(54.26, 54.80, t); b = rampe(54.52, 55.20, t)**1.3; z = arbre(24); bouge24(z, t)
    rond = lambda x, y, r: f'M{x-r:.1f} {y}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z'
    s = FOND(INK); bg = rond(537, 800, 1500*b+.1)
    s += clip(bg, suite(z[0:3])) + clip(rond(MX, MY, MR-4+800*f), suite(z[3:5]) + suite(z[6:63]))
    s += el(MX, MY, MR, MR, '#f6e8cb')
    # les croisillons avancent des bords vers le centre de la lune
    r = MR*(1-rampe(54.34, 54.80, t)); s += clip(rond(MX, MY, MR+800*f), clip('M-10 -10H1100V1400H-10Z'+rond(MX, MY, r), suite(z[63:67]))) if r > .5 else suite(z[63:67])
    return s + clip(bg, suite(z[67:82]) + lueur(t) + S(z[82]))


# ------------------------------------------------------------ 24 : la confidence ; la lune devient le miroir
def bouge24(z, t):
    for i in range(8, 63): mv(z[i], f'translate({13*math.sin(1.7*t+i*.9):.1f} 0)')
    mv(z[82][5], f'translate(532 823) scale({1+.1*math.sin(9*t):.3f} {1+.16*math.sin(15*t)*math.sin(6.1*t):.3f}) translate(-532 -823)')


lueur = lambda t: el(537, 830, 150, 150, SABLE, op=.10+.04*math.sin(11*t))
def camera24(t):
    """Un seul travelling avant, lent et régulier, de l'ouverture de la fenêtre jusqu'à la lune."""
    u = max(0, min(1, (t-54.80)/3.92)); return 1+.19*(2*u*u if u < .25 else u-.125)
PIV = (560, 720)
def avance24(t, s):
    z = camera24(t); return g(f'translate({PIV[0]} {PIV[1]}) scale({z:.5f}) translate({-PIV[0]} {-PIV[1]})', s) if z > 1 else s


def plan24(t):
    z = arbre(24); bouge24(z, t); return suite(z[0:82]) + lueur(t) + S(z[82])


CADRE25 = lambda: suite(arbre(25)[3:5])
def plan2425(t):
    k = rampe(57.98, 58.72, t); z = camera24(t); e = math.exp(mix(math.log(z), math.log(3.2), k)); lx, ly = PIV[0]+z*(627-PIV[0]), PIV[1]+z*(387-PIV[1])   # le travelling ne s'arrête pas : il accélère vers la lune
    s = g(f'translate({mix(lx, 567, k):.2f} {mix(ly, 628, k):.2f}) scale({e:.4f}) translate(-627 -387)', plan24(t))
    rx, ry = mix(123*z, 354, k), mix(123*z, 493, k); x, y = mix(lx, 567, k), mix(ly, 628, k)
    # le mur du 25 s'ouvre à partir du bord de la lune : elle est déjà le miroir
    w = rampe(58.22, 58.80, t); f = 1+2.1*w**1.5; a, b = (rx+4+58*min(1, w*4))*f, (ry+4+58*min(1, w*4))*f
    dy = 620*(1-sort(58.36, 58.95, t)); table = g(f'translate(0 {dy:.0f})', suite(arbre(25)[11:14]))
    if w > 0:
        cadre = el(x, y, rx+60, ry+61, INK, '#dcbd72', 7) + el(x, y, rx+32, ry+35, '#463330', '#c49a36', 11)
        s += clip(f'M{x-a:.1f} {y:.1f}a{a:.1f} {b:.1f} 0 1 0 {2*a:.1f} 0a{a:.1f} {b:.1f} 0 1 0 {-2*a:.1f} 0Z', suite(arbre(25)[0:3]) + cadre)
    s += el(x, y, rx, ry, teinte('#f6e8cb', '#dcbd72', k), INK, 8*k+.01)
    if t > 58.36:                                            # son chapeau arrive avec la table, son reflet avec lui
        ov = f'M{x-rx+4:.1f} {y:.1f}a{rx-4:.1f} {ry-4:.1f} 0 1 0 {2*rx-8:.1f} 0a{rx-4:.1f} {ry-4:.1f} 0 1 0 {-2*rx+8:.1f} 0Z'
        s += clip(ov, g(f'translate({-1100*(1-sort(58.5, 58.95, t)):.0f} 0)', suite(arbre(25)[6:8])) + g(f'translate(0 {dy:.0f})', reflet(t))) + table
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
    s += p('M526 1206L554 1206L640 1400H440Z', INK) + g('translate(540 1210) scale(-1.08 1.08)', marcheur(.29, 1, 0, 1-rampe(69.62, 70.06, t))) if w > 0 else ''
    return s + FOND(INK, 1-rampe(67.50, 67.86, t))


# ------------------------------------------------------------ 27b : il s'agenouille et embrasse la terre
import corps as CO
GESTE = 71.56                                                # « il s'agenouille » : un genou, l'autre, puis les mains, puis le front


OMBRE27 = lambda v=1: p(f'M-10 -900H1100V{mix(-400, 60, v):.0f}L-10 {mix(-200, 560, v):.0f}Z', INK, op=.5*v)
def plan27b(t, sol_seul=False):
    v = rampe(70.08, 70.92, t)                               # les couleurs s'échangent, la foule s'affaisse et devient le sol
    ciel, sol = teinte(OCRE, ROUGE, v), teinte(ROUGE, OCRE, v); x, y, r = mix(540, 448, v), mix(470, 640, v), mix(430, 392, v)
    s = '' if sol_seul else FOND(ciel) + el(x, y, r, r, sol) + OMBRE27(v)
    m = 1-sort(70.5, 71.3, t)
    s += g(f'translate(0 {460*m:.0f})', A.ville(985, .52, col=BX, graine=5) + g('translate(812 -60)', p('M70 1080V800Q70 706 176 694Q282 706 282 800V1080Z', BX) + p('M158 700V664H194V700ZM168 668V624H146V608H168V576H184V608H206V624H184V668Z', BX)))
    if v < 1: s += g(f'translate(0 {760*v**1.2:.0f})', foule(t)+p('M-10 1000H1100V1500H-10Z', INK)) + p('M508 1010H572L860 1400H220Z', OCRE, op=1-rampe(70.08, 70.4, t))
    e = sort(70.32, 71.10, t); corps = p(CO.chemin(CO.silhouette(t-GESTE, 2.5*math.sin(1.9*t))), INK)
    s += g(f'translate({540+(660-540)*e-660:.1f} {mix(1210, 1012, e)-1012:.1f}) translate(660 1012) scale({mix(.235, 1, e):.4f}) translate(-660 -1012)', corps)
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
    """La caméra se lève : la place descend, le soleil reste, la feuille arrive derrière lui."""
    k = rampe(73.62, 74.14, t); fond = ''
    if k < 1: fond = FOND(ROUGE) + g(f'translate(0 {-900*k:.0f})', OMBRE27())
    s = fond + g(f'translate(0 {-1480*(1-k):.0f})', clip('M-10 -400H1100V1372H-10Z', plan28(t, False)) if k < 1 else plan28(t, False))
    r = mix(392, 89, k); x, y = mix(448, XS, k), mix(640, YS, k); i = amorti(t-74.14, .10, 11, 34)
    s += el(x, y, r*(1+i), r*(1+i), teinte(OCRE, R, k)) + g('', el(x, y, r*.785, r*.78, 'none', CREAM, 4) + el(x, y, r*.53, r*.51, 'none', '#c49a36', 5), rampe(73.98, 74.14, t))
    if k < 1: s += clip(f'M{x-r:.1f} {y:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z', g(f'translate(0 {-900*k:.0f})', OMBRE27())) + g(f'translate(0 {1480*k:.0f})', plan27b(t, True) + p('M-10 1390H1100V2900H-10Z', INK))
    return s


# ------------------------------------------------------------ 28 → 29 : la feuille devient la neige
NEIGE = '#f6e8cb'
def ombre29(v): return p(f'M-30 -40H1140V{40-420*v:.0f}L-30 {470-420*v:.0f}Z', BRUN, op=.50)   # le soir, en biais, comme dans tout l'épisode


def sonia(cycle, m=1.):
    """Sonia, de profil vers la gauche : fichu, châle bordé d'ocre, longue jupe. 128 de haut."""
    w = 2*math.pi*cycle; a, b = 3.2*m*math.sin(2*w), 2.4*m*math.sin(2*w+1.3)
    s = p(poly(lissage([(-9, -84), (-12, -62), (-20+a*.5, -26), (-27+a, 0, 1), (0, 2.5), (27+b, 0, 1), (17+b*.5, -30), (11, -62), (9, -84)], 8)), INK)
    s += p(poly(lissage([(-4, -106), (-13, -95), (-17, -76), (-14, -58, 1), (4, -50), (25+b*.6, -40, 1), (17, -72), (10, -97), (5, -106)], 8)), INK)
    s += tr(f'M-14 -58Q4 -49 {25+b*.6:.1f} -40', OCRE, 3.2) + tr(f'M-5 -101Q2 -80 {21+b*.4:.1f} -52', OCRE, 2)
    return s + p(poly(lissage([(-5, -100), (-9, -106), (-8.5, -109, 1), (-12, -112, 1), (-9.5, -116), (-9, -122), (-3, -128), (5, -126.5), (9.5, -119), (9, -109), (13, -101, 1), (6, -99)], 8)), INK)


def ombre_tour(t):
    """Le mirador s'allonge sur la neige, et sort par le bas de l'image."""
    inc = .24+.022*(t-75.6); q = lambda x, y: (797+(x-797)*(1+(505-y)*.0017)+(505-y)*inc, 505+(505-y)*3.45)
    P = lambda *z: p(poly([q(*a) for a in z]), NOIX)
    s = P((730, 515), (752, 515), (752, 300), (730, 300)) + P((839, 515), (861, 515), (861, 300), (839, 300)) + P((708, 240), (880, 240), (880, 318), (708, 318)) + P((672, 246), (797, 152), (911, 246))
    return s + P((737, 336), (850, 420), (850, 430), (737, 346)) + P((850, 336), (737, 420), (737, 430), (850, 346))


def plan29(t, ciel=True):
    """Le bagne. Même composition que la première planche, en affiche : trois masses (ciel, neige, ombres), deux silhouettes."""
    z = arbre(29); v = sort(75.62, 76.35, t); m = 190*(1-v)
    s = (FOND(SABLE) + el(359, 379+240*(1-v), 243, 243, NEIGE) + ombre29(0)) if ciel else ''
    # la palissade, de grands pieux coiffés de neige ; le mirador, une fenêtre allumée
    pal = ''; Y = lambda x: 500-.074*x
    for i in range(-1, 31):
        x = i*37; h = 9*math.sin(i*2.3)+6*math.sin(i*5.1); y = Y(x)+h
        pal += p(f'M{x} {y+150:.0f}V{y:.0f}L{x+17.5} {y-27:.0f}L{x+35} {y:.0f}V{y+150:.0f}Z', INK) + p(f'M{x+3} {y-1:.0f}L{x+17.5} {y-27:.0f}L{x+32} {y-1:.0f}Q{x+24} {y-9:.0f} {x+17} {y-3:.0f}Q{x+9} {y+4:.0f} {x+3} {y-1:.0f}Z', NEIGE)
    tour = p('M730 300H752V520H730ZM839 300H861V520H839ZM708 240H880V318H708ZM672 246L797 152L911 246Z', INK) + tr('M741 336L850 424M850 336L741 424', INK, 10)
    tour += p('M727 251H782V298H727Z', INK) + p('M797 251H859V298H797Z', ROUGE) + p('M672 246L797 152L911 246L886 240L797 178L700 240Z', NEIGE)
    s += g(f'translate(0 {m:.0f})', tour + pal)
    sol = 'M-10 622Q338 546 1110 502V1400H-10Z'; o = ''
    for i in range(-1, 31):                                  # l'ombre des pieux, en dents de scie, couchée vers nous
        x = i*37; y = 615-.103*(x+18); q = lambda a, b: f'{a+b*(.30+.03*(t-75.6)):.0f} {y+b:.0f}'
        o += p(f'M{q(x-3, -30)}L{q(x, 74)}L{q(x+19, 108)}L{q(x+38, 70)}L{q(x+40, -30)}Z', NOIX)
    d = ''.join(p(c, SABLE, op=.8) for c in ('M250 1010Q520 930 820 985Q560 975 250 1010Z', 'M330 1300Q660 1180 1110 1250V1330Q700 1230 330 1300Z', 'M210 830Q330 790 470 806Q340 812 210 830Z'))
    s += p(sol, NEIGE) + clip(sol, o + d + ombre_tour(t))
    # lui devant, à pas lents ; elle le suit et le rejoint. Leurs traces restent dans la neige
    E = 1.38; l = t-75.6; X0, Y0 = 640-62*l, 868+9*l; cyc = 62*l/E/(2*PAS)
    e = smoother_(75.9, 78.3, t); X1, Y1 = X0+mix(300, 100, e), Y0+mix(34, 5, e); par = 940-X1
    tr_ = ''.join(p(f'M{x-11:.0f} {868+9*(640-x)/62+3+(5 if k % 2 else -4):.0f}h20q5 4 -2 7h-16q-8 -3 -2 -7Z', BRUN, op=.75) for k, x in enumerate(np.arange(1120, X0+20, -PAS*E)))
    s += clip(sol, tr_)
    lui, elle = marcheur(cyc), sonia(par/112); incl = .30+.03*(t-75.6)
    omb = lambda X, Y, sx, k, d: g(f'translate({X:.1f} {Y:.1f}) matrix(1 0 {-incl:.3f} -1.25 0 0) scale({sx:.3f} {k:.3f})', d.replace(INK, NOIX).replace(OCRE, NOIX))
    s += clip(sol, omb(X0, Y0, -E, E, lui) + omb(X1, Y1, 1.36, 1.36, elle))
    s += g(f'translate({X0:.1f} {Y0:.1f}) scale({-E} {E})', lui) + g(f'translate({X1:.1f} {Y1:.1f}) scale(1.36)', elle)
    # la porte du dortoir, et les jours comptés
    b = sort(75.5, 75.95, t); pl = p('M-50 1420V674L147 611L228 1420Z', NOIX) + tr('M147 611L228 1420M66 640L104 1420', INK, 12) + p('M-50 660L150 596L153 624L-50 690Z', NEIGE)
    for i in range(8):
        y = 752+62*i; pl += g('', tr(f'M{8+4*i} {y}l{104} -31', OCRE, 13), rampe(75.66+.075*i, 75.72+.075*i, t))
    s += g(f'translate({-260*(1-b):.0f} 0)', pl)
    rr = random.Random(9)
    for i in range(30):                                      # la neige tombe, lente, à gros flocons
        c, w, a = rr.uniform(0, 1080), rr.uniform(5, 11), rr.uniform(0, 1); y = (a*620+(38+w*5)*(t-75)) % 620-20
        s += el(c+14*math.sin(t*.9+i), y, w*.6, w*.6, '#fffaf0', op=min(1, (620-y)/120))
    return s


def smoother_(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)


def plan2829(t):
    k = rampe(75.12, 75.72, t); e = math.exp(math.log(4.6)*k)
    s = g(f'translate({mix(420, 540, k):.1f} {mix(500, 680, k):.1f}) scale({e:.3f}) translate(-420 -500)', plan28(t))
    s += FOND('#f6e8cb', rampe(75.28, 75.54, t))           # le papier vierge
    if t < 75.54: return s
    y = -20+1420*rampe(75.54, 76.00, t)                      # son bord descend et découvre le ciel ; ce qui reste de papier est la neige
    return plan29(t) + p(f'M-10 {y:.0f}L1100 {y-60:.0f}V1420H-10Z', '#f6e8cb')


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
    s += el(mix(359, 507, k), mix(379, 524, k), mix(243, 362, k), mix(243, 363, k), teinte('#f6e8cb', R, rampe(78.3, 78.95, t))) + vol(t, VOL30, 78.6, 20, 1.4) + (ombre29(1.2*k) if k < 1 else '')
    if k < 1: s += g(f'translate(0 {1150*k**1.3:.0f})', plan29(t, False))
    return s + g(f'translate(0 {860*(1-v):.0f})', plan30(t, seul=True))


# ------------------------------------------------------------ 30 → 31 : le soleil devient la cocarde
an = math.radians(-13.6); XC, YC = 752+.92*(76*math.cos(an)+26*math.sin(an)), 1086+.92*(76*math.sin(an)-26*math.cos(an))
SANS = g('', p(poly(lissage(CORPS)), INK) + tr('M-262 8C-206 -36 -150 -92 -74 -122C-26 -138 26 -138 74 -122C150 -92 206 -36 262 8', OCRE, 5, .75) + tr('M52 -126L70 -34', OCRE, 11))
def plan31(t, cocarde=True, mur=True):
    f = rampe(85.5, 87.5, t); q = 1-rampe(86.7, 87.7, t); e = 1-sort(82.86, 83.62, t); o = 1-sort(82.70, 83.30, t); h = 1-sort(82.72, 83.18, t)
    s = L(31, 0, 1) if mur else ''
    # l'ombre et lui entrent ensemble ; à la fin elle recule et s'efface, il ne reste que le chapeau
    s += g('', profil(520-26*math.sin(.5*(t-83))-150*f-900*e, 300+26*f, 4.9), .81*q)
    s += p(f'M-30 -900H1140V{240+150*f-1000*o:.0f}L-30 {848+150*f-1000*o:.0f}Z', INK, op=.74)
    return s + g(f'translate(0 {760*h:.1f})', L(31, 4, 5) + p('M-20 1390H1100V2300H-20Z', INK) + g('translate(752 1086) rotate(-13.6) scale(.92)', bicorne() if cocarde else SANS))


def plan3031(t):
    """Le paysage descend, la table monte ; le soleil reste seul au milieu et se pose sur le chapeau."""
    k = rampe(82.66, 83.30, t); b = rampe(82.58, 83.02, t); w = rampe(82.66, 83.02, t)
    x, y, r = mix(507, XC, k), mix(524, YC, k), mix(362, 29*.92, k**.8)
    s = suite(arbre(30)[0:1]) + g('', L(31, 0, 1), w) + g(f'translate(0 {-500*b:.0f})', vol(t, VOL30, 78.6, 20, 1.4))
    sol = el(x, y, r, r+(1-k), R) + el(x, y, r*19/29, r*19/29, CREAM, op=rampe(82.94, 83.16, t)) + el(x, y, r*9/29, r*9/29, INK, op=rampe(82.98, 83.2, t))
    if k < .5: return s + sol + plan31(t, False, False) + (g(f'translate(0 {900*b**1.2:.0f})', plan30(t, seul=True) + p('M-20 1390H1100V2400H-20Z', INK)) if b < 1 else '')
    return s + plan31(t, k >= 1, False) + sol


def dessin(t):
    if t < 46.34: return plan20(min(t, 46.05)) + FOND(INK, rampe(46.02, 46.32, t))
    if t < 49.14: return plan21(t)
    if t < 54.26: return plan23(t) + (fumee(t) if t > 50.60 else '')
    if t < 55.22: return avance24(t, plan2324(t))
    if t < 57.98: return avance24(t, plan24(t))
    if t < 58.96: return plan2425(t)
    if t < 63.72: return plan25(t)
    if t < 65.06: return plan26a(t)
    if t < 67.50: return plan26b(t)
    if t < 70.08: return plan27a(t)
    if t < 73.62: return plan27b(t)
    if t < 74.36: return plan2728(t)
    if t < 75.12: return plan28(t)
    if t < 76.02: return plan2829(t)
    if t < 78.20: return plan29(t)
    if t < 79.42: return plan2930(t)
    if t < 82.58: return plan30(t)
    if t < 83.32: return plan3031(t)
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
