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
FENTE = [(691, 187), (699, 184), (735, 562), (722, 553)]    # le rai de lumière de la porte du 12
OUV = [(470, -20), (690, -20), (968, 1400), (128, 1400)]


quad = lambda a, c, b, n=60: [tuple((1-w)**2*x+2*w*(1-w)*y+w*w*z for x, y, z in zip(a, c, b)) for w in (i/n for i in range(n+1))]
FIL = quad((214, -149), (277, -8), (218, 129)); FILB = quad((184, -122), (238, -12), (188, 109))   # le tranchant de la hache, dans son repère
def fil9(av): return quad((214, -149), (277, -8), (218, 129), 1000)[round(av*1000)]
def vue9(t):
    """Le fil, à l'écran : sommet, inclinaison, agrandissement. Il ne bouge pas ; c'est `vers_lui` qui avance."""
    return 540, 868, -86, 8.2


def repere(t):
    x, y, a, K = vue9(t); c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); return x-K*(246.5*c+9*q), y-K*(246.5*q-9*c), a, K


def ecran(pts, t):
    X0, Y0, a, K = repere(t); c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([(X0+K*(u*c-v*q), Y0+K*(u*q+v*c)) for u, v in pts])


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
def marcheur(cycle, pose=0., bras=0., face=0., penche=0.):
    """L'homme, à contre-jour, en long manteau. cycle : où il en est de sa marche (réglé sur la distance, les pieds ne glissent pas) ;
    pose : 1 = les deux pieds joints ; bras : 1 = il cherche l'équilibre ; face : 0 = de profil, 1 = vers nous ; penche : les bras compensent."""
    s = ''; m = 1-pose; w = 2*math.pi*cycle; hy = -56+m*(1.1-1.5*math.cos(2*w-.9)); dy = hy+56
    for d, sg in ((0, 1), (.5, -1)):                         # jambes : hanche, genou, cheville
        fx, fy, fa = pied((cycle+d) % 1); fx, fy, fa = fx*m-sg*5.5*pose, fy*m, fa*m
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
    return s + g(f'translate(0 {dy:.2f}) rotate({3.5*m*nez:.2f} 0 -56)', h)


def fin9(t): return [(mix(x, u, .08), mix(y, v, .08)) for (x, y), (u, v) in zip(FIL, FILB)]


T9 = 2.05                                                   # taille de l'homme
@lru_cache(None)
def chemin():
    q = ecran([fil9(i/1000) for i in range(1000)], 25.); return np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]/T9, q


DEP, ARR, FREIN, VIT = 24.60, 26.42, .75, 104               # il marche déjà quand le soleil se lève ; il ralentit, s'arrête
def lui9(t):
    """L'homme debout sur le fil : il marche, ralentit, joint les pieds, se tourne vers nous ; sur « capable », il vacille, puis laisse retomber les bras."""
    S_, q = chemin(); r = max(0, ARR-t); reste = VIT*(r*r/(2*FREIN) if r < FREIN else r-FREIN/2)
    d = np.interp(470, range(1000), S_)-reste; x, y = np.interp(d, S_, q[:, 0]), np.interp(d, S_, q[:, 1]); y1 = np.interp(d+5, S_, q[:, 1])-y; x1 = np.interp(d+5, S_, q[:, 0])-x
    u = t-26.45; leve = smoother(26.36, 26.92, t); vac = leve*(1-smoother(26.98, 27.62, t))
    des = 5.2*math.sin(5.6*u)*math.exp(-.7*max(0, u)) if u > 0 else 0   # il penche, se rattrape, de moins en moins
    pente = math.degrees(math.atan2(y1, x1))*.45*(1-rampe(26.6, 27.5, t))
    s = marcheur(3.29-reste/(2*PAS), smoother(26.12, 26.56, t), vac, smoother(26.16, 26.66, t), 2.6*des)
    o = rampe(26.9, 27.5, t)                                 # le bord du manteau, un trait d'ocre : c'est lui qui va s'ouvrir
    s += tr('M0 -112V-33.5', OCRE, .55, o) if o > 0 else ''
    return x, y, g(f'translate({x:.2f} {y+1:.2f}) rotate({pente+des*vac:.2f}) scale({T9})', s)


def vers_lui(t):
    """Travelling avant, un seul mouvement régulier : départ et arrivée doux."""
    a, b, d = 26.05, 28.62, .7; v = max(0, min(b-a, t-a)); T = b-a
    s = v*v/(2*d) if v < d else v-d/2 if v < T-d else T-d-(T-v)**2/(2*d)
    return s/(T-d)


def plan9(t):
    """« Est-ce que je suis capable de cela ? » : il marche sur un fil. Il hésite ; on s'approche, jusqu'au noir de son manteau."""
    lever = sort(24.86, 25.70, t); q = vers_lui(t); z = math.exp(q*math.log(23)); x, y, lui = lui9(t); px, py = x, y-80*T9
    c = min(1, q*1.6); c = c*c*(3-2*c); cam = f'translate({mix(px, 560, c):.2f} {mix(py, 700, c):.2f}) scale({z:.4f}) translate({-px:.2f} {-py:.2f})'
    s = p('M-10 -10H1100V1400H-10Z', INK) + el(540, mix(1240, 640, lever), 345*z**.62, 345*z**.62, ROUGE)
    f = 1-rampe(24.62, 25.06, t)                             # le rai de la fenêtre s'étire et devient le fil
    n = 60; h = np.array([(mix(325, 739, i/n), 866) for i in range(n+1)]); b = np.array([(mix(325, 739, i/n), 872) for i in range(n+1)])
    fil = np.r_[mix(ecran(FIL, t), h, f), mix(ecran(fin9(t), t), b, f)[::-1]]
    sol = clip(poly(np.r_[fil[:n+1], [(1700, 2600), (-700, 2600)]]), p('M-800 -10H1900V2700H-800Z', INK)) + p(poly(fil), CREAM)
    return s + g(cam, sol + (lui if t > 24.90 else ''))


def plan89(t):
    """La façade s'éteint, le store descend : il ne reste que le bas de la fenêtre."""
    n = rampe(24.20, 24.50, t); h = mix(401, 866, rampe(24.34, 24.60, t))
    s = plan8(min(t, 24.24)) + p(f'M-10 -10H1100V1400H-10ZM325 401V871H739V401Z', INK, op=n) if n < 1 else p('M-10 -10H1100V1400H-10Z', INK) + clip('M325 401H739V871H325Z', plan8(24.24))
    return s + p(f'M320 396H744V{h:.1f}H320Z', INK) + p('M325 866H739V872H325Z', CREAM, op=rampe(24.40, 24.60, t))


def plan11(t):
    e = smoother(28.22, 29.12, t)                            # le manteau s'ouvre : on était déjà dedans
    f = rampe(30.02, 30.62, t)                               # « manteau » : il se referme sur le fil de la lame
    q = [(mix(mix(560, x, e), 700+(y+20)*.092, f), y) for x, y in OUV]
    ouv = poly(q); s = doublure(260*sort(28.6, 30.0, t))
    bal = amorti(t-28.5, 5.5, .8, 4.6) if 28.5 < t < 30.5 else 0
    axe = g(f'rotate({bal:.2f} 538 -40)', tr('M538 -20L538 300', INK, 36) + g('translate(462 378) rotate(-180) scale(1.22)', hache11(-1, 960)))
    s = p('M-10 -10H1100V1400H-10Z', INK) + clip(ouv, s + axe)
    # lisières et revers
    (ax, ay), (bx, by), (cx, cy), (dx, dy) = q; l = 24*(1-rampe(30.35, 30.62, t))*mix(.5, 1, rampe(28.22, 28.6, t))
    s += p(f'M{ax:.1f} {ay}L{dx:.1f} {dy}H{dx-l:.1f}L{ax-l:.1f} {ay}Z', OCRE) + p(f'M{bx:.1f} {by}L{cx:.1f} {cy}H{cx+l:.1f}L{bx+l:.1f} {by}Z', OCRE)
    o = (1-rampe(30.2, 30.6, t))*rampe(28.3, 28.8, t); ga, dr = ax-470, bx-690
    s += g(f'translate({ga:.1f} 0)', p('M446 -20L352 372L196 208L262 96L214 -20Z', NOIX) + p('M352 372L196 208L262 96L250 200Z', 'url(#tr_n)'), o)
    s += g(f'translate({dr:.1f} 0)', p('M714 -20L792 372L946 208L884 96L930 -20Z', NOIX) + p('M792 372L946 208L884 96L896 200Z', 'url(#tr_n)')
           + ''.join(el(x, y, 25, 25, OCRE) + el(x-8, y, 4.5, 4.5, INK) + el(x+8, y, 4.5, 4.5, INK) for x, y in [(906, 620), (952, 860), (1000, 1100)]), o)
    if f > 0:                                                # dernier éclat : le tranchant se redresse et devient le rai de lumière
        n = 24; arc = [(462+1.22*(180+56*math.sin(math.pi*i/n)), 378-1.22*(-126+239*i/n)) for i in range(n+1)]
        ext = [(462+1.22*(214+63*math.sin(math.pi*i/n)), 378-1.22*(-156+292*i/n)) for i in range(n+1)]
        droite = lambda P, Z: [(mix(P[0], Z[0], i/n), mix(P[1], Z[1], i/n)) for i in range(n+1)]
        w = rampe(30.34, 30.74, t); C = np.r_[ext, arc[::-1]]; D = np.r_[droite(FENTE[2], FENTE[1]), droite(FENTE[3], FENTE[0])[::-1]]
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
    L(12, 0); z = [net(copy.deepcopy(x)) for x in _c[12][1]]
    k = lambda *r: ''.join(S(z[i]) for q in r for i in (q if isinstance(q, range) else [q]))
    s = k(0, 1, 2, 3, 13) + k(range(14, 47))
    # son ombre ne s'arrête jamais : elle s'allonge de marche en marche, atteint la porte, et la coupe la prend en mouvement
    u = max(0, min(1, (t-30.72)/1.40)); n = .55*u + .45*sum(rampe(a, a+.29, t) for a in (30.72, 30.99, 31.26, 31.53, 31.80))/5
    sy, sx, c = mix(.36, 1.52, n), mix(1.18, .84, n), mix(-.10, .27, n)
    BRA = f'<g transform="{z[48].get("transform")}">{S(z[48][1])}</g>'
    CH = g('translate(461 744) rotate(-6) scale(.66 .60)', p('M-96 6Q0 26 96 6Q104 -4 92 -12Q0 6 -92 -12Q-104 -4 -96 6Z', INK) + p('M-58 -2L-62 -106Q0 -126 62 -106L58 -2Q0 12 -58 -2Z', INK))
    s += k(50, 51) + p('M-20 -20H440L432 575L-20 1000Z', INK, op=.35) + k(56, 57)
    s += p('M396 158L716 132L772 590L404 610Z', INK) + p('M412 176L704 152L746 566L420 584Z', NOIX) + p('M426 190L694 168L734 562L432 580Z', INK)
    # la porte est fermée : la lumière ne fait que filtrer
    s += k(52) + p('M438 575L450 206L691 187L722 553L438 573Z', INK) + p('M470 226L664 211L670 340L472 352ZM474 380L671 366L678 520L478 532Z', 'none', NOIX, 6)
    s += p('M457 418L461 218L676 202', 'none', '#c9a227', 4) + el(664, 397, 9, 9, '#c9a227') + k(58)
    s += g(f'translate(461 1364) matrix({sx:.4f} 0 {-c:.4f} {sy:.4f} 0 0) translate(-461 -1360)', k(47)+BRA+CH)
    o = 1-rampe(30.70, 31.05, t)                             # l'escalier sort du noir à partir du rai de lumière
    return s + p('M-10 -10H1100V1400H-10Z', INK, op=o) + (p(poly(FENTE), CREAM) if o > 0 else '')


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
    k = rampe(33.80, 34.62, t); x = -DEC*k
    if k == 1: return plan14(t)
    return g(f'translate({x:.1f} 0)', plan13(t) + clip('M852 -30H2000V1420H852Z', g(f'translate({DEC} 0)', plan14(t))))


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


def plan16(t):
    u = t-36.74; ch = -760*(1-min(1, max(0, (t-36.60)/.14))**2) - 1100*rampe(37.04, 37.34, t)**1.4
    s = p('M-10 -10H1100V1400H-10Z', ROUGE) + g('', L(2, 1), .8) + p('M-10 -10H1100V120L-10 620Z', INK, op=.55) + p('M-10 1130L1100 640V1400H-10Z', INK, op=.55)
    k = rampe(37.0, 37.42, t); w = rampe(37.06, 37.56, t); a, b = fentes()
    bas = 620+800*min(1, max(0, u)/.13)
    s += p('M-10 -10H1100V1400H-10Z', INK, op=.93*rampe(37.1, 37.45, t))
    c = mix(a, b, w)
    if u > 0:
        s += clip(f'M-20 600H1100V{bas:.0f}H-20Z' if w == 0 else 'M-20 -20H1100V1400H-20Z', p(poly(c), INK) + p(BRANCHES, INK, op=1-rampe(37.05, 37.3, t)))
        s += g('', p(poly(c), OCRE), k)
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
    s = p('M-10 -10H1100V1400H-10Z', OCRE) + p('M-10 -10H1100V1400H-10Z', ROUGE, op=r) + g('', L(13, 1), rampe(37.35, 37.7, t))
    s += p('M-10 1058H1100V1400H-10Z', NOIX) + p('M-10 1058H1100V1400H-10Z', B.BORDEAUX, op=r) + p('M-10 1048H1100V1074H-10Z', INK) + p('M-10 1080H1100V1089H-10Z', SABLE)
    return s


def cadre(jour=JOUR):
    return (f'<path d="M-10 -10H1100V1400H-10Z{jour}" fill="{INK}" fill-rule="evenodd" opacity=".90"/>' + p('M846 34L880 18V1052L972 1400H930L846 1052Z', INK, op=.45) + p('M846 34L880 18V1052H846Z', 'url(#tr_n)'))


def panier(t):
    """Lâché sur « frappe », il tombe jusqu'au sol, rebondit une fois et se couche."""
    u = max(0, t-40.62); T1 = .36; q = min(1, u/T1); v = max(0, u-T1); b = min(1, v/.24)
    return 496-26*q-44*rampe(0, .30, v), mix(836, 1212, q*q)-46*4*b*(1-b)+14*rampe(0, .24, v), -30*q**1.5-66*rampe(0, .28, v)+amorti(v-.26, 5, 9, 26)


def plan17(t):
    k = sort(37.62, 39.72, t); dx = 560*(1-k); mar = (1-rampe(39.3, 39.72, t)); b = 9*abs(math.sin((t-37.6)*5.4))*mar
    fig = p(poly(lissage(F17)), INK) + p('M566 1048H828L894 1400H504Z', INK)
    bal = 7*math.sin((t-37.6)*5.4)*mar + amorti(t-39.72, 6, 2.6, 7)
    pan = g(f'translate(496 836) rotate({bal:.2f} 0 -130)', PANIER)
    chute = rampe(40.54, 40.88, t)**1.4                       # le coup : l'ombre s'effondre, le panier tombe
    s = chambre(t)
    if chute < 1: s += clip('M356 -10H1100V1400H-10Z' if False else 'M-10 -10H1100V1400H-10Z', g(f'translate({dx+40*chute:.1f} {-b+1000*chute:.1f}) rotate({24*chute:.1f} 690 1050)', fig))
    if t < 40.62: s += g(f'translate({dx:.1f} {-b:.1f})', pan)
    else:
        x, y, a = panier(t); s += g(f'translate({x:.1f} {y:.1f}) rotate({a:.2f})', PANIER)
    if t > 40.36:                                            # la hache entre par la droite, s'arme, s'abat sur « frappe »
        a = mix(80, 26, sort(40.36, 40.56, t)) - 26*rampe(40.60, 40.74, t)**1.5 + amorti(t-40.74, 3, 9, 34)
        s += g(f'rotate({a:.2f} 1302 1190)', g('translate(262 -40)', BRASHACHE()))
    return s + cadre()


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
    if t < 24.62: return plan89(t)
    if t < 28.24: return plan9(t)
    if t < 30.76: return plan11(t)
    if t < 32.08: return plan12(t)
    if t < 34.54: return plan1314(t)
    if t < 36.60: return plan15(t)
    if t < 37.58: return plan16(t)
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
