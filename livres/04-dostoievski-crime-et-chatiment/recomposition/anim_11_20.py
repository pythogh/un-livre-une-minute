"""Livre 4 · plans 11 à 20 animés avec leurs raccords, calés sur la voix.
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/anim_11_20.py [début fin [instants…]]"""
import copy, io, math, random, re, sys, concurrent.futures as cf
from functools import lru_cache
from pathlib import Path
import numpy as np, resvg_py
from PIL import Image
import planches as Q, affiches as A, affiches2 as B
from affiches import L, p, tr, el, g, clip, poly, lissage, LAME, MANCHE, INK, OCRE, SABLE, CREAM, NOIX, BRUN, ROUGE, ET, _c
from anim_1_3 import rampe, sort, S, mv, FPS, W, H
from anim_4_10 import arbre, net, suite, mix, contour, polygone, vol, plan8
from piece3d import piece3d
from matiere import matiere

DEBUT, FIN = 24.24, 46.08
OUT = Path('out/anim-11-20')
OUT = Path(__import__('os').environ.get('SORTIE', OUT))
R12 = '#bc2332'
amorti = lambda u, a, k, w: a*math.exp(-u*k)*math.sin(u*w) if u > 0 else 0


# ------------------------------------------------------------ 10 → 11 → 12 : la hache passe sous le manteau
import escalier as E12
from rue import rue
FENTE = E12.fente()    # le rai de lumière de la porte du 12
FIL11 = .55*300/138*22/2/24                               # le fil du 10, à l'arrivée du travelling : même épaisseur
OUV = [(470, -20), (690, -20), (968, 1400), (128, 1400)]


def smoother(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return f**3*(f*(6*f-15)+10)


PAS = 41                                                    # longueur d'un pas, pour un homme de 138 de haut
def pied(f):
    """Un pied au fil du cycle (0 à 1) : posé, il reste collé au fil pendant que le corps avance ; puis il se lève et passe devant."""
    A = .58*PAS
    if f < .58: u = f/.58; return A-2*A*u, 0, -16*max(0, 1-u/.22)+30*max(0, (u-.72)/.28)**1.5
    u = (f-.58)/.42; e = u*u*(3-2*u); return -A+2*A*e, -8.5*math.sin(math.pi*u)**.9, 30*(1-e)**2-16*e**3


TETE_FACE = [(-6.6, -115), (-8, -121), (-8.8, -127), (-8.6, -132), (-5.4, -136.4), (0, -137.6), (4.6, -137), (8.4, -134.4), (8.4, -130), (8.6, -127), (8.2, -123.6), (7.2, -119), (6, -115)]
TETE_PROFIL = [(476, 790), (479, 775), (466, 755), (468, 738), (477, 726), (503, 714), (524, 718), (543, 733), (535, 748), (545, 766), (536, 770), (530, 787), (506, 783)]   # celle du 05
def marcheur(cycle, pose=0., bras=0., face=0., penche=0., dos=0., pw=0.):
    """L'homme, à contre-jour, en long manteau. cycle : où il en est de sa marche (réglé sur la distance, les pieds ne glissent pas) ;
    pose : 1 = les deux pieds joints ; bras : 1 = il cherche l'équilibre ; face : 0 = de profil, 1 = vers nous ; penche : les bras compensent."""
    s = ''; m = 1-pose; w = 2*math.pi*cycle; hy = -56+m*(1.1-1.5*math.cos(2*w-.9)); dy = hy+56
    for d, sg in ((0, 1), (.5, -1)):                         # jambes : hanche, genou, cheville
        fx, fy, fa = pied((cycle+d) % 1); fx, fy, fa = fx*m-sg*5.5*pose, fy*m-dos*9*max(0, math.sin(pw)*sg), fa*m   # dos : il s'éloigne, un pied puis l'autre
        hx = -sg*4*pose; ax, ay = fx-2*math.sin(math.radians(fa)), fy-4-3*max(0, math.sin(math.radians(fa))); dx, dyy = ax-hx, ay-hy
        q = min(math.hypot(dx, dyy), 53.9); c = math.sqrt(max(0, 27**2-(q/2)**2))*(1-.8*pose); kx, ky = hx+dx/2-dyy/q*-c, hy+dyy/2+dx/q*-c
        s += p(poly(lissage([(hx-6.5, hy, 1), (hx+6.5, hy, 1), (kx+5, ky), (ax+3.4, ay, 1), (ax-3.4, ay, 1), (kx-4.6, ky)], 6)), INK)
        av, ar = mix(10.5, 4+2.2*(sg < 0), face), mix(3.8, 4+2.2*(sg > 0), face)
        s += g(f'translate({ax:.2f} {ay:.2f}) rotate({fa:.1f})', p(poly(lissage([(-ar, 4, 1), (-ar+.2, -1), (0, -3), (av*.5, -.4), (av, 2.4), (av, 4, 1)], 6)), INK))
    h = ''
    for sg in (-1, 1):                                       # manches ; en marchant, chaque bras balance avec la jambe opposée
        bal = m*(1-face)*math.cos(w-.35+(math.pi if sg > 0 else 0)); b1 = max(0, min(1, bras*1.12)); b2 = max(0, min(1, bras*1.25-.25))   # l'avant-bras suit avec un temps de retard
        a = math.radians(sg*mix(8*face, 80, b1)+21*bal-penche*bras); b = math.radians(sg*mix(-7*face, 96, b2)+(26*bal+13)*(1-face)*(1-bras)-1.5*penche*bras)
        E = (sg*mix(3, 12.5, face), -103); C = (E[0]+24*math.sin(a), E[1]+24*math.cos(a)); M_ = (C[0]+21*math.sin(b), C[1]+21*math.cos(b)); D_ = (M_[0]+7*math.sin(b), M_[1]+7*math.cos(b))
        n = lambda th, l: (l*math.cos(th), -l*math.sin(th)); z = [(E, a, 6), (C, (a+b)/2, 5), (M_, b, 5.4)]
        q = [(P[0]+n(th, l)[0], P[1]+n(th, l)[1]) for P, th, l in z] + [(P[0]-n(th, l)[0], P[1]-n(th, l)[1]) for P, th, l in z[::-1]]
        h += p(poly(lissage([(x, y, 1) if k in (2, 3) else (x, y) for k, (x, y) in enumerate(q)], 8)), INK) + tr(f'M{M_[0]:.2f} {M_[1]:.2f}L{D_[0]:.2f} {D_[1]:.2f}', INK, 6)
    e = mix(.74, 1, face); o = m*math.sin(2*w-1.7); r_ = -3.2*m  # le manteau : les pans traînent un peu derrière et s'ouvrent à chaque pas
    g_, d_ = r_-2.6*o, r_*.4+2.6*o
    h += p(poly(lissage([(x*e+dx, y) for x, y, dx in [(-6, -115, 0), (-14, -110, 0), (-17.5, -101, 0), (-14.5, -80, 0), (-15, -66, g_*.3), (-19.5, -36, g_)]] + [(-19.5*e+g_, -34, 1), ((g_+d_)/2, -32.5-.6*o), (19.5*e+d_, -34, 1)] + [(x*e+dx, y) for x, y, dx in [(19.5, -36, d_), (15, -66, d_*.3), (14.5, -80, 0), (17.5, -101, 0), (14, -110, 0), (6, -115, 0)]], 8)), INK)
    h += p(poly(lissage([(x*mix(.8, 1, face), y, *z) for x, y, *z in [(-9, -111), (-8.4, -121, 1), (-3, -117), (3, -117), (8.4, -121, 1), (9, -111)]], 6)), INK)   # le col relevé
    nez = 1-face                                             # la tête, un peu baissée
    h += g(f'rotate({5*nez+m*1.5*math.sin(2*w):.2f} 0 -112)', tr('M0 -110V-122', INK, 8) + p(poly(lissage([(mix(a, (x-502)*.31, nez), mix(b, -138+(y-714)*.31, nez), *([1] if k > 6 and nez > .3 or k == 7 else [])) for k, ((a, b), (x, y)) in enumerate(zip(TETE_FACE, TETE_PROFIL))], 8)), INK))
    return s + g(f'translate({1.2*dos*math.sin(pw):.2f} {dy-1.3*dos*abs(math.sin(pw)):.2f}) rotate({3.5*m*nez+1.7*dos*math.sin(pw):.2f} 0 -56)', h)


def revers(q=None):
    """Col et boutons : cousus au bord du manteau, ils le suivent quand il s'ouvre. q : l'ouverture (rien = manteau fermé)."""
    q = q or [(560, y) for _, y in OUV]; (ax, ay), (bx, by), (cx, cy), (dx, dy) = q
    G = lambda x, y: (x-(470-342*(y+20)/1420)+mix(ax, dx, (y+20)/1420), y); D = lambda x, y: (x-(690+278*(y+20)/1420)+mix(bx, cx, (y+20)/1420), y)
    s = ''
    for F, m in ((G, lambda x: x), (D, lambda x: {446: 714, 352: 792, 196: 946, 262: 884, 214: 930, 250: 896, 641: 556, 478: 727}[x])):
        P = lambda *z: poly([F(m(x), y) for x, y in z])
        s += p(P((641, -830), (446, -20), (352, 372), (196, 208), (262, 96), (214, -20), (478, -790)), NOIX) + p(P((352, 372), (196, 208), (262, 96), (250, 200)), 'url(#tr_n)')
    for y in (620, 860, 1100):
        x = D(690+278*(y+20)/1420+91, y)[0]; s += el(x, y, 25, 25, OCRE) + el(x-8, y, 4.5, 4.5, INK) + el(x+8, y, 4.5, 4.5, INK)
    return s


def plan11(t):
    e = rampe(28.20, 29.12, t)                               # le manteau s'ouvre : on était déjà dedans
    f = rampe(30.02, 30.62, t)                               # « manteau » : il se referme sur le fil de la lame
    q = [(mix(mix(560, x, e), FENTE[0][0]+4+(y-FENTE[0][1])*(FENTE[3][0]-FENTE[0][0])/(FENTE[3][1]-FENTE[0][1]), f), y) for x, y in OUV]
    ouv = poly(q); s = doublure(260*sort(28.6, 30.0, t))
    bal = amorti(t-28.5, 5.5, .8, 4.6) if 28.5 < t < 30.5 else 0
    axe = g(f'rotate({bal:.2f} 538 -40)', tr('M538 -20L538 300', INK, 36) + g('translate(462 378) rotate(-180) scale(1.22)', hache11(-1, 960)))
    s = p('M-10 -10H1100V1400H-10Z', INK) + clip(ouv, s + axe)
    # lisières et revers
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = q; l = 24*(1-rampe(30.35, 30.62, t))*mix(FIL11, 1, rampe(28.20, 28.6, t))
    s += p(f'M{ax:.1f} {ay}L{dx:.1f} {dy}H{dx-l:.1f}L{ax-l:.1f} {ay}Z', OCRE) + p(f'M{bx:.1f} {by}L{cx:.1f} {cy}H{cx+l:.1f}L{bx+l:.1f} {by}Z', OCRE)
    s += g('', revers(q), 1-rampe(30.2, 30.6, t))
    if t < 28.32:                                            # la fin du travelling du 10 se prolonge ici, sans arrêt
        from rue import zoom_lui, ZL
        s = p('M-10 -10H1100V1400H-10Z', INK) + g(f'translate(560 700) scale({zoom_lui(t)/ZL:.5f}) translate(-560 -700)', s)
    if f > 0:                                                # dernier éclat : le tranchant se redresse et devient le rai de lumière
        n = 24; arc = [(462+1.22*(180+56*math.sin(math.pi*i/n)), 378-1.22*(-126+239*i/n)) for i in range(n+1)]
        ext = [(462+1.22*(214+63*math.sin(math.pi*i/n)), 378-1.22*(-156+292*i/n)) for i in range(n+1)]
        droite = lambda P, Z: [(mix(P[0], Z[0], i/n), mix(P[1], Z[1], i/n)) for i in range(n+1)]
        w = rampe(30.06, 30.66, t); C = np.r_[ext, arc[::-1]]; D = np.r_[droite(FENTE[2], FENTE[1]), droite(FENTE[3], FENTE[0])[::-1]]
        s += p(poly(mix(C, D, w)), CREAM, op=rampe(30.02, 30.3, t))
    return s


def melange(a, b, k): return '#%02x%02x%02x' % tuple(round(mix(int(a[i:i+2], 16), int(b[i:i+2], 16), k)) for i in (1, 3, 5))


def hache11(sx, long, vrai=1):
    """Le fer tourne autour du manche ; le manche garde son épaisseur."""
    b = list(ET.fromstring('<svg>'+Q.HACHE+'</svg>')); man = [copy.deepcopy(x) for x in b[:2]]; man[0].set('d', f'M{-25-9*(1-vrai):.1f} 34L{mix(-10, -35, vrai):.1f} {-long:.0f}L{mix(10, 27, vrai):.1f} {-long:.0f}L{32+4*(1-vrai):.1f} 46Z')
    if vrai < 1:                                             # encore une ombre : tout est noir, puis le bois et le fil s'éclairent
        for x in man+b[2:]:
            for y in x.iter():
                for c in ('fill', 'stroke'):
                    v = y.get(c)
                    if v and v.startswith('#'): y.set(c, melange('#241e21', v, vrai))
    return S(man[0]) + clip(man[0].get('d'), S(man[1])) + g(f'scale({sx:.3f} 1)', suite(b[2:]))


def doublure(d=260):
    """L'intérieur du manteau : un satin rouge, de grands plis, le soir qui descend dessus."""
    s = p('M-10 -20H1100V1400H-10Z', ROUGE)
    for a, b, c, w in [(500, 236, 330, .9), (548, 452, 520, .55), (606, 640, 700, .9), (668, 830, 905, .6)]:
        s += p(f'M{a} -20C{a-10} 420 {b} 900 {b-30} 1400H{c}C{c+6} 900 {a+26} 430 {a+16} -20Z', B.BORDEAUX, op=w)
        s += p(f'M{a} -20C{a-10} 420 {b} 900 {b-30} 1400H{(b+c)/2-20:.0f}C{(b+c)/2:.0f} 900 {a+8} 430 {a+8} -20Z', 'url(#tr_n)', op=.55)
    return s + p(f'M-10 -20H1100V{-110+d:.0f}L-10 {380+d:.0f}Z', INK, op=.52)


# ------------------------------------------------------------ 12 : son ombre monte l'escalier
def plan12(t):
    """Des marches en aplats, un couloir qui file vers la porte. Son ombre monte devant nous ; au bout, c'est déjà la scène du 13 : on y arrive sans coupe."""
    return E12.escalier(t, plan1314(t))


# ------------------------------------------------------------ 13 → 14 : la sonnette, puis la serrure rouge ne bouge plus
def plan13(t):
    z = arbre(13); u = t-32.22; a = -11+20*math.exp(-max(0, u)*1.15)*math.sin(max(0, u)*11.5)
    c = z[-1]; mv(c, f'rotate({a:.2f} 353 471)'); mv(c[0], f'translate({-1.6*(a+11):.1f} 0)'); c[-1].set('opacity', '0')
    s = suite(z[:-1]) + tr(f'M0 247H{218-2*abs(a)*.2:.0f}', '#dcbd72', 12, 0)
    for i in range(3):                                       # le son, de plus en plus faible
        b = u-.12-i*.42
        if 0 < b < .75:
            r = 190+260*b; o = (1-b/.75)*(.95-.28*i)
            for sg in (-1, 1):
                P = [(353+sg*r*math.cos(v), 610+r*.8*math.sin(v)) for v in np.linspace(-.55, .55, 12)]
                s += tr('M'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in P), CREAM, 8-1.6*i, o)
    return s + S(c)


def plan14(t, fond=True):
    z = arbre(14); k = 1-sort(34.80, 35.24, t); w = rampe(35.60, 35.98, t)**1.4          # 1 = fermée ; w : les battants s'ouvrent en grand
    z[6].set('d', 'M768 -10h1300v1390h-1300Z'); z[15].set('d', 'M836 857h1300v39h-1300Z')
    dr, ga = -266*k+640*w, -640*w
    for i in (6, 10, 11, 13, 15, 23, 24, 25): mv(z[i], f'translate({dr:.1f} 0)')
    for i in (5, 8, 9, 12, 14, 17, 18, 19, 20, 21, 22): mv(z[i], f'translate({ga:.1f} 0)')
    M = list(z)[26:]; n = len(M)-1
    for i, x in enumerate(M):
        h = 0 if i <= n/2 else 1; ch = w*w*900                # la chaîne cède
        mv(x, f'translate({(dr if h else ga) if w else -266*k*i/n:.1f} {64*k*math.sin(math.pi*i/n)+ch*(.25+abs(i-n/2)**.3*.35 if w else 0):.1f})')
    trou = suite(z[0:2]) + g(f'translate(0 {900*w:.0f})', suite(z[2:4]))
    if t > 35.60: trou = mur15(t)+(bras15(t))+g(f'translate(0 {1700*w:.0f})', suite(z[2:4]))
    return trou + suite(z[5:7]) + (S(z[7]) if not w else '') + suite(z[8:16]) + (S(z[16]) if not w else g('', S(z[16]), 1-w)) + suite(z[17:26]) + suite(M)


DEC = 852                                                   # le montant de la sonnette finit exactement au bord gauche du 14
def plan1314(t):
    k = rampe(33.92, 34.66, t); x = -DEC*k
    if k == 1: return plan14(t)
    return g(f'translate({x:.1f} 0)', plan13(t) + clip('M852 -30H2000V1420H852Z', g(f'translate({DEC} 0)', plan14(t))) + p('M849 -10H856V1400H849Z', CREAM))


# ------------------------------------------------------------ 15 : c'est fait
def mur15(t): return suite(arbre(15)[0:6])
BRASHACHE = lambda: ''.join(S(net(y)) for y in arbre(15)[7])


def bras15(t):
    """L'ombre se lève, s'arme… puis s'abat sur « fait »."""
    a = mix(-62, 17, sort(35.70, 36.12, t)) + 7*rampe(36.12, 36.38, t) - 66*rampe(36.40, 36.56, t)**1.6
    return g(f'rotate({a:.2f} 1040 1230)', BRASHACHE())


def plan15(t): return plan14(t) if t < 36.0 else mur15(t) + bras15(t)


# ------------------------------------------------------------ 16 → 17 : la fente devient la lumière de la porte
CRAC = 'M604 640L650 742L596 800L640 892L520 980L566 1070L430 1160L452 1250L330 1400H610L640 1290L588 1240L700 1120L654 1040L772 930L712 860L770 780L716 720L742 640Z'
BRANCHES = 'M770 780L900 760L960 690L1090 672L964 720L916 792L772 830ZM520 980L400 960L330 1010L170 1000L322 1050L410 1000L540 1030ZM654 1040L790 1090L850 1190L980 1240L828 1220L762 1120L668 1090Z'
JOUR = 'M356 96L846 34V1052L930 1400H300L356 1052Z'
@lru_cache(None)
def fentes(): return contour(polygone(CRAC)), contour(polygone(JOUR))


def bois(nuit):
    """La porte rouge, vue de très près ; nuit : elle s'assombrit quand la pièce s'éclaire derrière."""
    return (p('M-10 -10H1100V1400H-10Z', ROUGE) + g('', L(2, 1), .8) + p('M-10 -10H1100V120L-10 620Z', INK, op=.55) + p('M-10 1130L1100 640V1400H-10Z', INK, op=.55)
            + p('M-10 -10H1100V1400H-10Z', INK, op=nuit))


def plan16(t):
    u = t-36.74; ch = -760*(1-min(1, max(0, (t-36.60)/.14))**2) - 1100*rampe(37.04, 37.34, t)**1.4
    k = rampe(36.96, 37.40, t); w = rampe(37.04, 37.70, t); a, b = fentes(); s = bois(.93*rampe(37.1, 37.55, t))
    bas = 620+800*min(1, max(0, u)/.13)
    c = mix(a, b, w)
    if u > 0:
        s += clip(f'M-20 600H1100V{bas:.0f}H-20Z' if w == 0 else 'M-20 -20H1100V1400H-20Z', p(poly(c), INK) + p(BRANCHES, INK, op=1-rampe(37.05, 37.3, t)))
        if k > 0: s += clip(poly(c), chambre(t) + p('M-10 -10H1100V1400H-10Z', INK, op=1-k))   # par la fente, c'est déjà la pièce du 17 qui s'éclaire
        s += clip(f'M-20 600H1100V{bas:.0f}H-20Z', tr('M604 640L650 742L596 800L640 892L520 980L566 1070L430 1160L452 1250L330 1400', CREAM, 6, 1-rampe(36.98, 37.15, t)))
        if u < .34:                                          # éclats de bois
            r = random.Random(3)
            for i in range(13):
                an, v = r.uniform(-3.0, -.15), r.uniform(700, 1500); X, Y = 640+math.cos(an)*v*u, 760+math.sin(an)*v*u+1900*u*u
                s += g(f'translate({X:.0f} {Y:.0f}) rotate({an*57+600*u:.0f})', p(f'M-{r.randint(18, 44)} -7L{r.randint(18, 40)} 0L-14 8Z', r.choice([CREAM, OCRE, INK])))
    fer = p('M-30 34L-40 -800L34 -800L38 46Z', OCRE) + p('M8 30L4 -800L34 -800L38 46Z', INK, op=.45) + p(LAME, INK) + p('M184 -122Q238 -12 188 109L218 129Q277 -8 214 -149Z', CREAM) + p('M-91 -69L40 -70Q139 -71 184 -122Q200 -90 206 -60Q120 -20 -91 -22Z', 'url(#pt_o)', op=.28)
    s += g(f'translate({470+ch*-.08:.1f} {110+ch:.1f}) rotate({66+amorti(u, 2.2, 14, 60):.2f}) scale(2.55)', fer)
    d = amorti(u, 20, 13, 62)
    return g(f'translate({d:.1f} {-d*.8:.1f}) translate(540 680) scale({1+.035*(1-w):.3f}) translate(-540 -680)', s)


# ------------------------------------------------------------ 17 et 18 : l'ombre de Lizaveta, puis celle de la hache
F17 = [(562, 322), (596, 262), (656, 246), (712, 276), (738, 340), (752, 400), (790, 470, 1), (742, 470), (752, 482), (776, 506), (800, 560), (812, 664), (786, 752), (800, 860), (828, 1052, 1),
       (566, 1052, 1), (576, 900), (596, 770), (590, 716, 1), (520, 722), (462, 704), (446, 678), (470, 664), (540, 668, 1), (556, 610), (578, 560), (606, 500), (612, 472), (590, 470, 1), (584, 484, 1),
       (566, 462), (578, 446), (556, 436), (548, 422, 1), (552, 412, 1), (544, 404, 1), (550, 394, 1), (526, 384, 1), (550, 344, 1)]
PANIER = tr('M-96 8C-98 -190 92 -190 98 8', INK, 16) + p('M-120 0H120L88 138Q0 154 -88 138Z', INK) + p('M-132 -8Q0 -24 132 -8V16Q0 6 -132 16Z', INK)


def chambre(t):
    r = rampe(40.42, 40.66, t)                               # tout passe au rouge
    s = p('M-10 -10H1100V1400H-10Z', OCRE) + p('M-10 -10H1100V1400H-10Z', ROUGE, op=r) + L(13, 1)
    s += p('M-10 1058H1100V1400H-10Z', NOIX) + p('M-10 1058H1100V1400H-10Z', B.BORDEAUX, op=r) + p('M-10 1048H1100V1074H-10Z', INK) + p('M-10 1080H1100V1089H-10Z', SABLE)
    return s


def cadre(e=1.):
    """Le bois de la porte, dans l'ombre, tout autour du jour ; e : l'épaisseur du montant apparaît."""
    return clip_hors(JOUR, bois(.93)) + p('M846 34L880 18V1052L972 1400H930L846 1052Z', INK, op=.45*e) + p('M846 34L880 18V1052H846Z', 'url(#tr_n)', op=e)


def clip_hors(d, dedans):
    """Tout sauf d (pair-impair)."""
    return f'<clipPath id="hors17"><path d="M-40 -40H1120V1420H-40Z{d}" clip-rule="evenodd"/></clipPath><g clip-path="url(#hors17)">{dedans}</g>'


def panier(t):
    """Lâché sur « frappe », il tombe jusqu'au sol, rebondit une fois et se couche."""
    u = max(0, t-40.62); T1 = .36; q = min(1, u/T1); v = max(0, u-T1); b = min(1, v/.24)
    return 496-26*q-44*rampe(0, .30, v), mix(836, 1212, q*q)-46*4*b*(1-b)+14*rampe(0, .24, v), -30*q**1.5-66*rampe(0, .28, v)+amorti(v-.26, 5, 9, 26)


def plan17(t):
    k = sort(37.70, 39.76, t); dx = 560*(1-k); mar = (1-rampe(39.3, 39.72, t)); b = 9*abs(math.sin((t-37.6)*5.4))*mar
    fig = p(poly(lissage(F17)), INK) + p('M566 1048H828L894 1400H504Z', INK)
    bal = 7*math.sin((t-37.6)*5.4)*mar + amorti(t-39.72, 6, 2.6, 7)
    pan = g(f'translate(496 836) rotate({bal:.2f} 0 -130)', PANIER)
    chute = rampe(40.54, 40.88, t)**1.4                       # le coup : l'ombre s'effondre, le panier tombe
    s = chambre(t)
    if chute < 1: s += clip('M356 -10H1100V1400H-10Z' if False else 'M-10 -10H1100V1400H-10Z', g(f'translate({dx+40*chute:.1f} {-b+1000*chute:.1f}) rotate({24*chute:.1f} 690 1050)', fig))
    if t < 40.62: s += g(f'translate({dx:.1f} {-b:.1f})', pan)
    else:
        x, y, a = panier(t); s += g(f'translate({x:.1f} {y:.1f}) rotate({a:.2f})', PANIER)
    hache = ''
    if t > 40.36:                                            # la hache entre par la droite, s'arme, s'abat sur « frappe »
        a = mix(80, 26, sort(40.36, 40.56, t)) - 26*rampe(40.60, 40.74, t)**1.5 + amorti(t-40.74, 3, 9, 34)
        hache = g(f'rotate({a:.2f} 1302 1190)', g('translate(262 -40)', BRASHACHE()))
    return s + cadre(rampe(37.72, 38.10, t)) + hache


# ------------------------------------------------------------ 18 → 19 : le manche devient le réverbère, et on court
LAMPE = 'M-16 0H16V-790H66L104 -1000H-104L-66 -790H-16ZM-150 -996L0 -1096L150 -996ZM-36 0H36V-160H-36Z'
@lru_cache(None)
def formes19():
    x = arbre(15)[7]; from shapely.affinity import translate as T
    from shapely.ops import unary_union as U
    h = U([polygone(y.get('d'), (y0.get('transform') or '')) for y0 in x for y in ([y0] if y0.get('d') else list(y0)) if y.get('d')])
    from shapely.geometry import Polygon as P
    h = T(h, 262, -40).buffer(2).intersection(P([(-60, -60), (1140, -60), (1140, 1400), (-60, 1400)]))
    return contour(h), contour(polygone(LAMPE, 'translate(560 1180)').buffer(1))


def reverbere(x, y, k):
    v = g('', p('M-52 -806L-86 -984H86L52 -806Z', CREAM) + tr('M-20 -984L-12 -806M20 -984L12 -806', INK, 8))
    o = p('M-30 -20L30 -20L-150 330H-330Z', INK)
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', o + p(LAMPE, INK) + v)


def quai(t):
    z = arbre(19); u = max(0, t-41.75)
    z[2].set('cx', f'{719+10*u:.1f}'); z[3].set('cx', f'{729+10*u:.1f}')
    s = suite(z[0:4]) + g(f'translate({-34*u:.1f} 0)', suite(x for x in z[4:432] if not x.get('filter')))
    return s + g(f'translate({-(150*u) % 63 - 63:.1f} {((150*u) % 63+63)*-.1009:.1f})', suite(x for x in z[432:447])) + suite(x for x in z[447:448])


def plan19(t):
    """Vue à la première personne : trois foulées, l'horizon monte et descend, les réverbères défilent."""
    u = t-41.82; f = 9.3
    haut = 34*abs(math.sin(u*f)) if u > 0 else 0; lat = 20*math.sin(u*f) if u > 0 else 0; rol = 1.7*math.sin(u*f) if u > 0 else 0
    s = quai(t); d = max(0, u)
    for i, (x0, y0, k0) in enumerate([(560, 1180, 1.0), (1500, 1210, 1.12), (2460, 1240, 1.25), (3420, 1260, 1.35)]):
        x = x0-(1150*d+900*d*d)
        if -500 < x < 1700 and (i or t > 41.80): s += reverbere(x, y0, k0)
    return g(f'translate({lat:.1f} {haut-10:.1f}) rotate({rol:.2f} 540 900) translate(540 680) scale(1.16) translate(-540 -680)', s)


def plan1819(t):
    w = rampe(41.34, 41.80, t); a, b = formes19()
    j0 = np.array([(356, 96), (846, 34), (846, 1052), (930, 1400), (300, 1400), (356, 1052)], float); j1 = np.array([(-60, -60), (1140, -60), (1140, 700), (1140, 1420), (-60, 1420), (-60, 700)], float)
    J = poly(mix(j0, j1, w)); T = lambda q: g('translate(0 -10) translate(540 680) scale(1.16) translate(-540 -680)', q)
    s = plan17(t) if w < 1 else ''
    c = mix(a, [(540+(x-540)*1.16, 670+(y-680)*1.16) for x, y in b], w)
    s = suite([]) + (p('M-10 -10H1100V1400H-10Z', INK) + g('', chambre(t)+cadre()))
    # le mur rouge glisse et découvre la ville : aucun fondu
    s += clip(J, T(quai(t)) + g(f'translate({-900*rampe(41.34, 41.60, t):.0f} 0)', clip('M-10 -10H900V1400H-10Z', chambre(t)))) + p(poly(c), INK)
    x = 540+(560-540)*1.16; y = 670+(1180-680)*1.16
    s += g(f'translate({x:.1f} {y:.1f}) scale(1.16)', p('M-52 -806L-86 -984H86L52 -806Z', CREAM) + tr('M-20 -984L-12 -806M20 -984L12 -806', INK, 8), rampe(41.62, 41.8, t))
    s += g('', g(f'translate({x:.1f} {y:.1f}) scale(1.16)', p('M-30 -20L30 -20L-150 330H-330Z', INK)), rampe(41.6, 41.8, t))
    # le panier sort par le bas
    x, y, a = panier(t); s += g(f'translate({x-60*w:.1f} {y+520*w**1.3:.0f}) rotate({a-20*w:.1f})', PANIER) if w < 1 else ''
    return s


# ------------------------------------------------------------ 20 : sous la pierre
@lru_cache(None)
def porche(): return L(20, range(2, 141))
def pierre():
    return (p('M64 1090L128 770L330 574L640 520L900 640L1032 880L1010 1066L560 1140Z', NOIX) + p('M330 574L640 520L900 640L700 742L402 760Z', SABLE) + p('M128 770L330 574L402 760L300 1112L64 1090Z', BRUN)
            + p('M900 640L1032 880L1010 1066L742 1110L700 742Z', INK) + p('M402 760L700 742L742 1110L560 1140L300 1112Z', 'url(#tr_n)', op=.55) + p('M330 574L402 760L128 770Z', OCRE)
            + p('M64 1090L300 1112L560 1140L1010 1066L1004 1088L560 1166L300 1136L70 1112Z', INK))


def plan20(t):
    u = t-44.12; j = rampe(44.72, 46.0, t)
    s = L(20, 0) + el(699, 284+330*j, 213, 213, R12) + porche()
    # « et n'y touche jamais » : les jours passent, l'ombre tourne, l'herbe pousse
    s += p('M-10 594L811 685L268 1420H-20Z', INK, op=.74) + p(f'M-10 {1150-1180*j:.0f}L1100 {1260-1180*j:.0f}V1420H-10Z', INK, op=.5*rampe(0, .15, j))
    s += p('M-10 1130L1100 1066V1400H-10Z', INK)
    # la pièce arrive en roulant et tombe au pied du mur
    q = min(1, max(0, (t-43.10)/.66)); q1 = 1-(1-q)**1.7; X = mix(1290, 566, q1); RP = 138; Y = 1076-RP
    if 43.08 < t < 44.30:
        s += el(X-14, 1078, RP*.8, 15, INK, op=.6) + piece3d(X, Y, RP, 24+10*(1-q)*math.sin(q*6)+amorti(t-43.76, 9, 5, 14), (X-566)/RP*57.3-42, ep=.2)
    # la pierre tombe sur « pierre »
    c = min(1, max(0, (t-43.86)/.26)); y = -1250*(1-c*c) + (-22*abs(math.sin(u*19))*math.exp(-u*11) if u > 0 else 0)
    if t > 43.86: s += g(f'translate(0 {y:.1f}) rotate({-7*(1-c)+amorti(u, 1.6, 9, 26):.2f} 560 1100)', pierre())
    if 0 < u < .55:                                          # poussière
        r = random.Random(8)
        for i in range(22):
            sd = r.choice((-1, 1)); v = r.uniform(120, 620); X, Y = (90 if sd < 0 else 1000)+sd*v*u, 1110-r.uniform(20, 330)*u+260*u*u
            s += el(X, Y, r.uniform(5, 15)*(1-u), r.uniform(4, 11)*(1-u), SABLE, op=.8*(1-u/.55))
    for x, h, k, a in [(92, 1.0, 1, 0), (168, .62, -1, .12), (986, .95, -1, .05), (1040, .7, 1, .2), (420, .42, 1, .3), (884, .5, 1, .34)]:
        v = sort(44.75+a, 45.75+a, t)
        if v > 0: s += g(f'translate({x} {1176 if x < 300 or x > 900 else 1196}) scale({h*k:.2f} {h*v*1.25:.3f}) rotate({3*math.sin(2.3*t+x):.1f})', p('M-3 0Q-12 -139 -78 -155Q-20 -143 -7 -97Q-15 -190 40 -242Q7 -153 15 -47Q39 -118 85 -134Q53 -83 20 0Z', '#8a6b31') + tr('M2 -20Q-4 -120 26 -200', INK, 5))
    d = amorti(u, 17, 12, 58)
    s = g(f'translate(0 {d:.1f})', s)
    # le noir du porche passe au nouveau plan dans le sens de la course
    m = sort(42.70, 43.20, t)
    if m < 1: return plan19(t) + g(f'translate({1240*(1-m):.1f} 0)', p('M-190 -40H70V1420H-190Z', INK) + clip('M-2 -40H1100V1420H-2Z', s))
    return p('M-10 -10H1100V1400H-10Z', INK) + s


def dessin(t):
    if t < 28.20: return rue(t)
    if t < 30.76: return plan11(t)
    if t < E12.FIN12: return plan12(t)
    if t < 34.54: return plan1314(t)
    if t < 36.60: return plan15(t)
    if t < 37.72: return plan16(t)
    if t < 41.34: return plan17(t)
    if t < 41.82: return plan1819(t)
    if t < 42.70: return plan19(t)
    return plan20(t)


def image(i):
    t = i/FPS
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{dessin(t)}</svg>'
    im = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB'))
    Image.fromarray(matiere(im, i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    a, b = map(float, sys.argv[1:3]) if len(sys.argv) > 2 else (DEBUT, FIN)
    ids = [round(float(x)*FPS) for x in sys.argv[3:]] or list(range(round(a*FPS), math.ceil(b*FPS)))
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, ids, chunksize=4))
