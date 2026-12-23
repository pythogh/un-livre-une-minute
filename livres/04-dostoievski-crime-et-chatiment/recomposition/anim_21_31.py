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
from anim_11_20 import smoother, plan20, amorti, marcheur, PAS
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
JAMBES23 = [(-54, 0, 1), (-46, -52), (-30, -67), (-4, -72), (26, -72), (33, -58), (28, -44), (-4, -42), (-28, -40), (-34, 0, 1)]
def assis(t):
    """Assis de profil. Il s'effondre d'os en os : la tête part la première, la nuque suit, puis le dos s'arrondit. Rien ne se déforme : tout pivote."""
    tete, nuque, dos = (smoother(a, b, t) for a, b in ((53.02, 53.44), (53.06, 53.56), (53.12, 53.70)))
    os_ = [(20, 2), (22, 1+15*dos), (20, 2+21*dos), (12, 3+16*nuque), (11, 6+18*nuque)]   # longueur, inclinaison vers l'avant ajoutée à chaque vertèbre
    P = [(10., -56.)]; a = -4.; A = [a]
    for l, d in os_: a += d; A.append(a); P.append((P[-1][0]-l*math.sin(math.radians(a)), P[-1][1]-l*math.cos(math.radians(a))))
    larg = [(20, 21), (18.5, 18), (19, 18), (15.5, 16.5), (6.2, 6.2), (4.5, 1.5)]                  # devant, derrière
    n = lambda k, d: (P[k][0]-d*math.cos(math.radians(A[k])), P[k][1]+d*math.sin(math.radians(A[k])))
    buste = [n(k, larg[k][0]) for k in range(6)]+[n(k, -larg[k][1]) for k in range(5, -1, -1)]
    b = a+20*tete; cx, cy = P[-1][0]-11*math.sin(math.radians(b))-2.5*math.cos(math.radians(b)), P[-1][1]-11*math.cos(math.radians(b))+2.5*math.sin(math.radians(b))
    crane = [(-11, 13), (-13.5, 4), (-13, -8), (-6, -17), (4, -18), (13, -10), (14, 0), (9, 10), (2, 15), (-6, 17)]
    # le bras : épaule, coude, main posée sur la cuisse ; elle ne bouge pas, le coude plie
    E = (P[3][0]+1, P[3][1]+6); M_ = (-30, -70); dx, dy = M_[0]-E[0], M_[1]-E[1]; q = math.hypot(dx, dy); l = 38; h = math.sqrt(max(0, l*l-(q/2)**2)); C = (E[0]+dx/2-dy/q*h, E[1]+dy/2+dx/q*h)
    if C[0] < E[0]+dx/2+dy/q*h: C = (E[0]+dx/2+dy/q*h, E[1]+dy/2-dx/q*h)
    return (p(poly(lissage(JAMBES23, 8)), INK) + p(poly(lissage(buste, 8)), INK) + p(f'M{E[0]:.1f} {E[1]:.1f}L{C[0]:.1f} {C[1]:.1f}L{M_[0]} {M_[1]}', 'none', INK, 11)
            + g(f'translate({cx:.2f} {cy:.2f}) rotate({-b:.2f})', p(poly(lissage(crane, 8)), INK)))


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
    s += g(f'translate({x} {y})', tr('M34 -96V0M-22 -48V0M-22 -48H34', INK, 7) + assis(t))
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
    x = -330+1530*rampe(62.20, 63.02, t); s = ''               # l'éclat de lumière passe : devant lui son chapeau, derrière lui le bicorne
    if t < 63.02: s += clip(f'M{x+110} 0H2600V1300H{x-230}Z', g(f'translate({572+dx:.1f} {672+dy:.1f}) rotate({3+2.2*tb*math.sin(t*39):.2f}) scale(.98)', CHAPEAU()))
    if t > 62.20: s += clip(f'M-1600 0H{x+110}L{x-230} 1300H-1600Z', REFLET())
    return s


VERRE = 'M213 628A354 493 0 1 1 921 628A354 493 0 1 1 213 628Z'
def plan25(t):
    s = suite(arbre(25)[0:8]); s += clip(VERRE, reflet(t))
    q = rampe(62.20, 63.02, t); x = -330+1530*q
    if 0 < q < 1: s += clip(VERRE, p(f'M{x} 0H{x+220}L{x-120} 1300H{x-340}Z', '#fffaf0'))
    for i, P in enumerate(FISS):
        k = rampe(63.00+.16*i, 63.52+.10*i, t)
        if k > 0: d = trace(P, k); s += tr(d, INK, 13) + g('translate(5 1)', tr(d, CREAM, 4))
    s += suite(arbre(25)[11:13]) + S(arbre(25)[13])
    return s


def camera25(t):
    """Un travelling avant, à peine sensible, vers le miroir ; à la fin du 26a, il plonge dedans."""
    v = max(0, t-58.96); s = v*v/2.4 if v < 1.2 else v-.6
    return (1+.020*s)*math.exp(math.log(3.7)*plonge26(t))
def plonge26(t): f = max(0., min(1., (t-64.22)/(65.06-64.22))); return f*f*(3-2*f)
def vers25(t, s): return g(f'translate({mix(567, 540, plonge26(t)):.2f} {mix(628, 680, plonge26(t)):.2f}) scale({camera25(t):.5f}) translate(-567 -628)', s)
@lru_cache(None)
def parquet26():
    L(1, 0); return suite(x for x in list(copy.deepcopy(_c[1]))[:140] if not x.get('filter'))


def plan26a(t):
    u = t-63.72; n = rampe(63.72, 64.15, t)
    # derrière le verre, il y avait le parquet du premier plan : on y plonge par le cadre vide
    q = plonge26(t); e = mix(1.06, 1.02, q); Z = camera25(t)
    s = suite(arbre(25)[0:3]) + FOND(INK, n) + CADRE25() + clip(VERRE, FOND(INK) + g(f'translate(567 628) scale({e/Z:.5f}) translate(-540 -680)', parquet26()))
    s += g('', suite(arbre(25)[11:13]), 1-rampe(63.9, 64.3, t))
    hx = max(0, u-.1); chap = g(f'translate({-900*hx*hx:.0f} {1500*hx*hx:.0f}) rotate({-120*hx:.1f} 494 1102)', S(arbre(25)[13]))
    corps = suite(arbre(25)[5:8]) + reflet(63.7)
    for i, (d, (dx, dy), a, (cx, cy)) in enumerate(Q.MORCEAUX):
        v = max(0, u-(.42, .02, .14, .30, .08)[i]); ch = 2100*v*v; lat = dx*2.6*v; ro = a*3.4*v
        if ch < 1700: s += g(f'translate({lat+14:.1f} {ch+16:.1f}) rotate({ro:.1f} {cx} {cy})', clip(VERRE, clip(d, FOND(INK))), .5*min(1, v*6)) + g(f'translate({lat:.1f} {ch:.1f}) rotate({ro:.1f} {cx} {cy})', clip(d, clip(VERRE, corps + tr(d, INK, 11) + g('translate(4 1)', tr(d, CREAM, 3)))))
    s += chap                                                # le chapeau reste devant le miroir, et tombe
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
    s += g(f'translate(26 {30-1160*(1-c*c):.0f}) rotate({ro:.1f} 330 560) rotate(13 778 536)', p(ECLAT, INK))   # son ombre tombe avec lui
    s += g(f'translate(0 {y:.1f}) rotate({ro:.1f} 330 560)', g('rotate(13 778 536)', clip(ECLAT, p('M0 200H700V1000H0Z', '#f6f0e4') + suite(o[1:10]))))
    for i, q in enumerate(['M752 190L934 150L1010 262L880 330Z', 'M760 470L842 520L770 590Z', 'M250 1010L372 960L350 1096Z', 'M870 860L960 900L884 960Z']):
        v = min(1, max(0, (t-65.16-.07*i)/.24)); yy = -1300*(1-v*v)
        s += g(f'translate(16 {20+yy:.0f})', p(q, INK)) + g(f'translate(0 {yy:.0f})', p(q, '#f6f0e4') + (p('M250 1010L372 960L310 1056Z', '#c9a227') if i == 2 else ''))
    d = amorti(t-65.34, 13, 13, 58)
    s = g(f'translate({d:.1f} {-d*.6:.1f}) translate(540 680) scale(1.02) translate(-540 -680)', s)
    return s + FOND(INK, rampe(67.12, 67.50, t))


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
    s += p('M526 1206L554 1206L640 1400H440Z', INK) + g('translate(540 1210) scale(-1.08 1.08)', marcheur(.29, 1, 0, 1)) if w > 0 else ''
    return s + FOND(INK, 1-rampe(67.50, 67.86, t))


# ------------------------------------------------------------ 27b : il s'agenouille et embrasse la terre
import corps as CO
GESTE = 71.56                                                # « il s'agenouille » : un genou, l'autre, puis les mains, puis le front


OMBRE27 = lambda v=1: p(f'M-10 -900H1100V{mix(-400, 60, v):.0f}L-10 {mix(-200, 560, v):.0f}Z', INK, op=.5*v)
@lru_cache(None)
def de_face():
    """Sa silhouette de face du 27a, au repère du 27b : bord gauche et bord droit à chaque hauteur."""
    k = 1.08/.235; svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">' + p('M0 0H1080V1360H0Z', '#ffffff') + g(f'translate(660 1012) scale({-k:.4f} {k:.4f})', marcheur(.29, 1, 0, 1)) + '</svg>'
    return bords(np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('L')) < 128)


def bords(M):
    ys = np.where(M.any(1))[0]; L = M[ys].argmax(1); D = M.shape[1]-M[ys][:, ::-1].argmax(1); u = np.linspace(0, len(ys)-1, 260)
    return ys[0], ys[-1]+1, np.interp(u, np.arange(len(ys)), L), np.interp(u, np.arange(len(ys)), D)


def il_tourne(T):
    """Il se tourne pendant que le décor change, d'un seul mouvement : à chaque hauteur, sa largeur de face glisse vers celle de son profil."""
    P = CO.silhouette(T-GESTE, 2.5*math.sin(1.9*T)); q = rampe(69.80, 71.15, T)
    if q >= 1: return CO.chemin(P)
    import cv2
    M = np.zeros((H, W), np.uint8)
    for G in ([P] if P.geom_type == 'Polygon' else P.geoms): cv2.fillPoly(M, [np.round(np.array(G.exterior.coords)*16).astype(np.int32)], 1, shift=4)
    a, b = de_face(), bords(M > 0); h, c, L, D = (mix(m, n, q) for m, n in zip(a, b)); y = np.linspace(h, c, 260)
    return poly(np.r_[np.c_[L, y], np.c_[D, y][::-1]])


def plan2727(t):
    """Aucune couleur ne se mélange : le soleil rouge grandit jusqu'à remplir le ciel, la foule s'agenouille derrière l'horizon,
    et le chemin de lumière où il se tient se redresse derrière lui : c'est le soleil du 27b. Lui grandit toujours devant."""
    from anim_4_10 import contour, polygone
    T, t = t, 70.02+(t-69.50)*.69                         # le mouvement part dès « à tous » et s'achève quand il plie le genou : aucun arrêt
    f = max(0., min(1., (t-70.02)/1.42)); v = f*f*(3-2*f); w = rampe(70.02, 70.86, t)
    s = FOND(OCRE) + el(540, 470+60*w, 430+900*w**1.3, 430+900*w**1.3, ROUGE)
    s += el(mix(540, 448, v), mix(1420, 640, v), 392, 392, OCRE)
    if v < 1: s += foule2(T, 760*rampe(70.04, 70.84, t))
    h = 1000+4*v; s += p(f'M-10 {h:.1f}H1100V1400H-10Z', INK)
    # un vrai lever de soleil : un disque parfait, du début à la fin, monte derrière la foule ; le chemin de lumière est son reflet, il se retire vers l'horizon
    bas = mix(1400, h, v); dem = lambda y: 32+288*(y-1010)/390
    c_, w0 = mix(540, 520, v), mix(1, 1.9, v)
    if bas > h+1: s += p(poly([(c_-dem(h)*w0, h), (c_+dem(h)*w0, h), (c_+dem(bas)*w0, bas), (c_-dem(bas)*w0, bas)]), OCRE)
    s += (OMBRE27(rampe(70.35, 71.2, t)) if t > 70.35 else '')
    m = 1-sort(70.86, 71.40, t)
    s += clip(f'M-10 -10H1100V{h:.1f}H-10Z', g(f'translate(0 {500*m:.0f})', A.ville(985, .52, col=BX, graine=5) + g('translate(812 -60)', p('M70 1080V800Q70 706 176 694Q282 706 282 800V1080Z', BX) + p('M158 700V664H194V700ZM168 668V624H146V608H168V576H184V608H206V624H184V668Z', BX))))
    f = max(0., min(1., (t-70.32)/1.07)); o = f*f*(3-2*f)   # lui : il ne monte sur le ciel qu'une fois la foule passée et le soleil derrière lui
    x, y, e = mix(540, 660, o), mix(1210, 1012, o), math.exp(mix(math.log(.235), 0, o)); l = 190*(1-v)**1.5
    if l > 1: s += p(poly([(x-60*e, y-4), (x+60*e, y-4), (x+60*e+86*(1-o), y+l), (x-60*e-86*(1-o), y+l)]), INK)
    s += g(f'translate({x-660:.1f} {y-1012:.1f}) translate(660 1012) scale({e:.4f}) translate(-660 -1012)', p(il_tourne(T), INK))
    return s + p(f'M-10 {mix(1430, h, v):.1f}H1100V1400H-10Z', INK) + paves27(rampe(70.95, 71.4, t))


def foule2(t, d): return g(f'translate(0 {d:.1f})', foule(t))


def plan27b(t, sol_seul=False):
    if t < 71.5 and not sol_seul: return plan2727(t)
    v = 1
    ciel, sol = teinte(OCRE, ROUGE, v), teinte(ROUGE, OCRE, v); x, y, r = mix(540, 448, v), mix(470, 640, v), mix(430, 392, v)
    s = '' if sol_seul else FOND(ciel) + el(x, y, r, r, sol) + OMBRE27(v)
    m = 1-sort(70.5, 71.3, t)
    s += g(f'translate(0 {460*m:.0f})', A.ville(985, .52, col=BX, graine=5) + g('translate(812 -60)', p('M70 1080V800Q70 706 176 694Q282 706 282 800V1080Z', BX) + p('M158 700V664H194V700ZM168 668V624H146V608H168V576H184V608H206V624H184V668Z', BX)))
    if v < 1: s += g(f'translate(0 {760*v**1.2:.0f})', foule(t)+p('M-10 1000H1100V1500H-10Z', INK)) + p('M508 1010H572L860 1400H220Z', OCRE, op=1-rampe(70.08, 70.4, t))
    e = sort(70.32, 71.10, t); corps = p(CO.chemin(CO.silhouette(t-GESTE, 2.5*math.sin(1.9*t))), INK)
    s += g(f'translate({540+(660-540)*e-660:.1f} {mix(1210, 1012, e)-1012:.1f}) translate(660 1012) scale({mix(.235, 1, e):.4f}) translate(-660 -1012)', corps)
    s += p(f'M-10 {mix(1400, 1004, sort(70.08, 70.95, t)):.0f}H1100V1400H-10Z', INK)
    return s + paves27(1)


def paves27(n):
    q = ''; ys = [1040, 1072, 1116, 1176, 1256, 1366]
    for i, yy in enumerate(ys):
        q += tr(f'M-10 {yy}H1100', NOIX, 3+i*.6)
        if i+1 < len(ys):
            for j in range(-9, 10):
                h = lambda T: 540+(j+(i % 2)*.5)*(T-930)*1.05
                q += tr(f'M{h(yy):.0f} {yy}L{h(ys[i+1]):.0f} {ys[i+1]}', NOIX, 3+i*.6)
    return g('', q, n)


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
NEIGE, PALE = '#f6e8cb', '#fffaec'


def sonia(cycle, m=1.):
    """Sonia, de profil vers la gauche : fichu, châle bordé d'ocre, longue jupe. 128 de haut."""
    w = 2*math.pi*cycle; a, b = 3.2*m*math.sin(2*w), 2.4*m*math.sin(2*w+1.3)
    s = p(poly(lissage([(-9, -84), (-12, -62), (-20+a*.5, -26), (-27+a, 0, 1), (0, 2.5), (27+b, 0, 1), (17+b*.5, -30), (11, -62), (9, -84)], 8)), INK)
    s += p(poly(lissage([(-4, -106), (-13, -95), (-17, -76), (-14, -58, 1), (4, -50), (25+b*.6, -40, 1), (17, -72), (10, -97), (5, -106)], 8)), INK)
    s += tr(f'M-14 -58Q4 -49 {25+b*.6:.1f} -40', OCRE, 3.2) + tr(f'M-5 -101Q2 -80 {21+b*.4:.1f} -52', OCRE, 2)
    return s + p(poly(lissage([(-5, -100), (-9, -106), (-8.5, -109, 1), (-12, -112, 1), (-9.5, -116), (-9, -122), (-3, -128), (5, -126.5), (9.5, -119), (9, -109), (13, -101, 1), (6, -99)], 8)), INK)


HZ = 500                                                    # l'horizon, une fois le recul terminé
def plan29(t, ciel=True):
    """La Sibérie. Presque rien : la neige, un camp minuscule à l'horizon, deux silhouettes. Un seul recul, lent : la feuille blanche devient la plaine."""
    k = smoother_(75.40, 78.15, t); Z = math.exp(math.log(2.45)*(1-k)); cx, cy = 400, 905      # on recule depuis eux
    hz = cy+(HZ-cy)*Z; zc = mix(1.30, 1, k); s = ''
    if ciel: s = FOND(SABLE) + el(359, 379+hz-HZ, 243, 243, PALE)
    # le camp, tout au loin : une ligne de pieux, un mirador
    camp = p('M856 505V436H861V505ZM889 505V436H894V505ZM848 410H902V438H848ZM838 412L875 384L912 412Z', INK) + tr('M859 442L891 482M891 442L859 482', INK, 3.5) + p('M878 414H894V429H878Z', ROUGE) + p('M838 412L875 384L912 412L905 410L875 390L845 410Z', NEIGE)
    x = 602
    while x < 1240: h = 25+4*math.sin(x*1.7)+2*math.sin(x*.61); camp += p(f'M{x} 512V{HZ-h+5:.1f}L{x+4} {HZ-h:.1f}L{x+8} {HZ-h+5:.1f}V512Z', INK); x += 9
    s += g(f'translate(0 {hz-HZ:.1f}) translate(700 {HZ}) scale({zc:.4f}) translate(-700 {-HZ})', camp)
    m = f'translate({cx} {cy}) scale({Z:.4f}) translate({-cx} {-cy})'
    sol = f'M-700 {HZ+9}Q300 {HZ-7} 1700 {HZ+5}V2400H-700Z'
    d = p('M-700 1230Q260 1075 1700 1185V2400H-700Z', '#ecd9ae') + p('M-700 640Q-60 610 330 622Q-100 628 -700 690Z', '#ecd9ae')   # deux grands plis, pas plus
    # leurs traces, depuis le camp
    X0, Y0 = 440-17*(t-75.4), 905; E = .25; cyc = 17*(t-75.4)/E/(2*PAS)
    e = smoother_(75.9, 78.3, t); X1 = X0+mix(74, 31, e); tra = ''
    q = lambda u: ((1-u)**2*690+2*u*(1-u)*980+u*u*(X1+8), (1-u)**2*(HZ+12)+2*u*(1-u)*760+u*u*(Y0+1))
    N = 74
    for i in range(N): u = (i/N)**.8; a, b = q(u); z_ = mix(.35, 1, u); tra += el(a, b+(1.6 if i % 2 else -1.6)*z_, 3.4*z_, 1.5*z_, BRUN)
    lui, elle = marcheur(cyc), sonia((74-(X1-X0)+17*(t-75.4)+20)/20.5)
    nait = sort(75.50, 75.86, t)                             # deux gouttes d'encre tombées sur la feuille ; elles se redressent, c'est eux
    omb = lambda X, sx, dd: g(f'translate({X:.2f} {Y0}) matrix(1 0 -.55 {-1.05*nait:.3f} 0 0) scale({sx} {abs(sx)})', dd.replace(INK, NOIX).replace(OCRE, NOIX))
    deb = lambda X, sx, dd: g(f'translate({X:.2f} {Y0}) scale({sx*(1.5-.5*nait):.4f} {abs(sx)*max(.05, nait):.4f})', dd)
    tra = clip(f'M{1500-1500*sort(75.5, 76.3, t):.0f} 400H1700V1000H{1500-1500*sort(75.5, 76.3, t):.0f}Z', tra)
    s += g(m, p(sol, NEIGE) + d + tra + g('', omb(X0, -E, lui) + omb(X1, .245, elle), .55) + deb(X0, -E, lui) + deb(X1, .245, elle))
    rr = random.Random(9)
    for i in range(16):                                      # quelques flocons, lents
        c, w, a = rr.uniform(0, 1080), rr.uniform(4, 8), rr.uniform(0, 1); y = (a*1400+(30+w*5)*(t-75)) % 1400-20
        s += el(c+14*math.sin(t*.9+i), y, w*.6, w*.6, '#fffaf0', op=rampe(75.9, 76.6, t))
    return s


def smoother_(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)


def plan2829(t):
    """On plonge dans un coin vierge de la feuille : ce blanc est déjà la neige."""
    if t >= 75.50: return plan29(t)
    k = smoother_(74.92, 75.48, t); e = math.exp(math.log(24)*k); u, v = 690, 1127
    return g(f'translate({mix(u, 540, k):.1f} {mix(v, 680, k):.1f}) scale({e:.3f}) translate({-u} {-v})', plan28(t)) + FOND(NEIGE, rampe(75.24, 75.48, t))


# ------------------------------------------------------------ 29 → 30 : la neige s'en va, le soleil rougit
VOL30 = [(250, 150, .7), (372, 206, .85), (520, 118, .52), (600, 178, .44)]
def soleil30(t): u = max(0, t-79.2); return 540, 524-7*u, 330+2.5*u
def ciel30(t):
    """Le matin : une trame, l'ombre du ciel en biais, de longs nuages gravés. Ils entrent et sortent avec le plan."""
    from ombre import loin
    w = rampe(78.45, 79.55, t)*(1-rampe(82.50, 82.95, t))
    if w <= 0: return ''
    s = g('', loin()[0], w) + p(f'M-30 -40H1140V{-50-420*(1-w):.0f}L-30 {290-420*(1-w):.0f}Z', OCRE); q = random.Random(11)
    for i in range(8):
        x, y, l = q.uniform(-60, 1080)+(t-80)*q.uniform(5, 12), q.uniform(90, 560), q.uniform(170, 430); h = q.uniform(2.6, 5.5)*w
        s += p(f'M{x-l/2:.1f} {y:.1f}Q{x:.1f} {y-h*1.7:.1f} {x+l/2:.1f} {y:.1f}Q{x:.1f} {y+h:.1f} {x-l/2:.1f} {y:.1f}Z', '#a9842c' if i % 2 else '#f3e2b0')
    return s


@lru_cache(None)
def rive30():
    """L'autre rive : la steppe, quelques bouleaux, des tentes de nomades, toutes petites. C'est ce qu'il regarde dans le livre."""
    s = p('M-10 604V566Q150 540 330 566T700 560Q900 536 1100 562V604Z', BRUN) + p('M-10 604V588Q200 574 420 588T1100 580V606H-10Z', INK); q = random.Random(4)
    for x in [18, 40, 66, 88, 119, 150, 884, 906, 934, 951, 984, 1012, 1037, 1066]:
        h = q.uniform(34, 74); s += p(f'M{x-2} 590L{x-1} {590-h:.0f}H{x+1}L{x+2} 590Z', INK) + p(f'M{x} {584-h:.0f}Q{x+h*.17:.0f} {590-h*.62:.0f} {x+h*.12:.0f} {590-h*.28:.0f}Q{x} {590-h*.18:.0f} {x-h*.12:.0f} {590-h*.28:.0f}Q{x-h*.17:.0f} {590-h*.62:.0f} {x} {584-h:.0f}Z', INK)
    for x, k in ((676, 1.), (722, .8), (762, 1.1), (812, .7)):
        s += p(f'M{x-19*k:.1f} 588V{588-13*k:.1f}Q{x} {588-36*k:.1f} {x+19*k:.1f} {588-13*k:.1f}V588Z', INK) + p(f'M{x-3*k:.1f} 588V{588-10*k:.1f}H{x+3*k:.1f}V588Z', OCRE)
    return s


def plan30(t, seul=False):
    """Un matin immense : le soleil, le fleuve, et eux deux, tout petits. Sur « il pleure », il tombe à genoux."""
    x, y, r = soleil30(t); s = '' if seul else FOND(SABLE)+ciel30(t)+el(x, y, r, r, R)+vol(t, VOL30, 78.6, 20, 1.4)
    for i, (x, h) in enumerate(((762, 150), (676, 120))):    # deux fumées, droites, dans l'air calme
        s += tr('M'+'L'.join(f'{x+(2+9*u)*math.sin(4.2*u-1.6*t+i):.1f} {552-h*u:.1f}' for u in (k/14 for k in range(15))), INK, 2.6, .55)
    s += p('M-10 598H1100V2400H-10Z', OCRE) + rive30(); q = random.Random(8); n = 20
    e = random.Random(21)
    for i in range(120):                                     # l'eau, gravée comme la Neva du 04
        u = (i+.5)/120; yy = 616+760*u**1.35; w = e.uniform(18, 58)*(.6+1.5*u); c = e.uniform(-40, 1120)+11*math.sin(1.1*t+i*.7); h = 1.1+2.3*u
        s += p(f'M{c-w:.1f} {yy:.1f}Q{c:.1f} {yy-h:.1f} {c+w:.1f} {yy:.1f}Q{c:.1f} {yy+h:.1f} {c-w:.1f} {yy:.1f}Z', '#7d5b1d' if i % 4 else '#ecd28c')
    for i in range(n):                                       # le reflet : des lames rouges qui respirent
        u = (i+.5)/n; yy = 612+730*u**1.25; w = 330*(1.05-.35*u)*q.uniform(.5, 1.)*(1+.13*math.sin(1.7*t+i*1.9)); h = 3+9*u; c = 540+q.uniform(-.25, .25)*330+16*math.sin(.9*t+i*2.3)
        s += p(f'M{c-w:.1f} {yy:.0f}Q{c:.1f} {yy-h:.1f} {c+w:.1f} {yy:.0f}Q{c:.1f} {yy+h:.1f} {c-w:.1f} {yy:.0f}Z', R)
    berge = 'M-10 1120Q260 1078 470 1136Q700 1200 850 1420V2400H-10Z'
    s += roseaux(t) + p(berge, INK) + clip(berge, ''.join(tr(f'M{a} {b}q{l*.5:.0f} {-l*.10:.0f} {l} {l*.12:.0f}', '#54403a', 3) for a, b, l in ((60, 1168, 120), (250, 1190, 90), (120, 1236, 170), (420, 1216, 110), (330, 1284, 180), (40, 1320, 130), (560, 1300, 120))))
    k = rampe(80.55, 81.75, t); b = .02*math.sin(5.2*(t-81.7))*rampe(81.7, 82, t)   # il sanglote, à peine
    lui = p(CO.chemin(CO.silhouette(1.27*k+b)), INK)
    return s + g('translate(252 1108) scale(-1.16 1.16)', sonia(0, 0)) + g('translate(312 1115) scale(.264) translate(-660 -1012)', lui)


def roseaux(t):
    """Des herbes et quelques roseaux sur la berge, à droite et à gauche d'eux."""
    q = random.Random(15); s = ''; f = lambda x: 1120-42*math.sin(max(0, min(1, x/470))*math.pi)*.9+(16*x/470) if x < 470 else 1136+(x-470)*.33+max(0, x-600)*.42
    for i in range(62):
        x = q.choice([q.uniform(-10, 150), q.uniform(420, 760), q.uniform(520, 800)]); y = f(x)+14; h = q.uniform(34, 105)*(1.15 if x > 420 else .9); a = q.uniform(-.28, .28)+.05*math.sin(1.5*t+x*.02); X, Y = x+h*math.sin(a)*1.3, y-h
        s += p(f'M{x-2.6:.1f} {y:.1f}Q{x+h*.18*a:.1f} {y-h*.55:.1f} {X:.1f} {Y:.1f}Q{x+h*.18*a+4:.1f} {y-h*.5:.1f} {x+2.6:.1f} {y:.1f}Z', INK)
        if i % 7 == 0: s += g(f'translate({X:.1f} {Y:.1f}) rotate({math.degrees(a)*1.3:.1f})', p('M-4.2 -4Q-5 -30 0 -36Q5 -30 4.2 -4Q0 2 -4.2 -4Z', INK)+tr('M0 -34V-46', INK, 2))
    return s


def plan2930(t):
    k = rampe(78.20, 79.20, t); v = sort(78.32, 79.42, t); s = FOND(SABLE)+ciel30(t); x, y, r = soleil30(t)
    s += el(mix(359, x, k), mix(379, y, k), mix(243, r, k), mix(243, r, k), teinte(PALE, R, rampe(78.3, 78.95, t))) + vol(t, VOL30, 78.6, 20, 1.4)
    if k < 1: s += g(f'translate(0 {1150*k**1.3:.0f})', plan29(t, False))
    return s + g(f'translate(0 {860*(1-v):.0f})', plan30(t, True))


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
    S30 = soleil30(82.6); k = rampe(82.66, 83.30, t); b = rampe(82.58, 83.02, t); w = rampe(82.66, 83.02, t)
    x, y, r = mix(S30[0], XC, k), mix(S30[1], YC, k), mix(S30[2], 29*.92, k**.8)
    s = FOND(SABLE) + ciel30(t) + g('', L(31, 0, 1), w) + g(f'translate(0 {-500*b:.0f})', vol(t, VOL30, 78.6, 20, 1.4))
    sol = el(x, y, r, r, R) + el(x, y, r*19/29, r*19/29, CREAM, op=rampe(82.94, 83.16, t)) + el(x, y, r*9/29, r*9/29, INK, op=rampe(82.98, 83.2, t))
    if k < .5: return s + sol + plan31(t, False, False) + (g(f'translate(0 {900*b**1.2:.0f})', plan30(t, True)) if b < 1 else '')
    return s + plan31(t, k >= 1, False) + sol


def dessin(t):
    if t < 46.34: return plan20(min(t, 46.05)) + FOND(INK, rampe(46.02, 46.32, t))
    if t < 49.14: return plan21(t)
    if t < 54.26: return plan23(t) + (fumee(t) if t > 50.60 else '')
    if t < 55.22: return avance24(t, plan2324(t))
    if t < 57.98: return avance24(t, plan24(t))
    if t < 58.96: return plan2425(t)
    if t < 63.72: return vers25(t, plan25(t))
    if t < 65.06: return vers25(t, plan26a(t))
    if t < 67.50: return plan26b(t)
    if t < 69.50: return plan27a(t)
    if t < 73.62: return plan27b(t)
    if t < 74.36: return plan2728(t)
    if t < 74.94: return plan28(t)
    if t < 75.50: return plan2829(t)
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
