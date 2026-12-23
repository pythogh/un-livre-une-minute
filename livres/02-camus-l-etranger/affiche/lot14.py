"""Livre 2 · 26 → 29, une seule nuit, une seule caméra.
27 : le pan de lumière où se découpe son ombre devient sa fenêtre, vue du dehors ; la caméra recule, la prison n'est plus qu'une petite lumière.
28 : même image ; des étoiles qui étaient déjà là se relient et dessinent l'homme sans nom ; cinq étoiles d'or s'allument, une puis quatre.
28 → 29 : la caméra replonge vers la fenêtre, qui devient la flaque de lumière. PYTHONPATH=outils python3 …/lot14.py [instants…]"""
from lot13 import *
import lot13 as L13, lot4 as L4
from lot4 import foule, parapluie
from affiche import _f
OUT = 'out/camus-lot14'
DEB = 62.26                                                   # l'aumônier est sorti
RECUL27 = (62.44, 65.00); FLAQUE = 68.02
OMBRE_N, MER_N, LIGNE_N, MUR_N = '#091830', '#0f2f5c', '#2b63a8', '#050c1a'
PAN = [(40, 350), (960, 452), (900, 1130), (0, 1130)]
FEN = [(60, 400), (700, 400), (700, 1130), (60, 1130)]        # la même lumière, redressée sur place : 640 × 730
HAUT = 125                                                    # la prison est remontée : les sous-titres passent sous la fenêtre
Z27 = 16.; WX27, WY27 = 520, 905                              # la fenêtre dans le paysage : 40 × 46


# ------------------------------------------------------------ le ciel : un seul, tout y tourne ensemble
CX, CY, K28 = 600, 312, .62
_T = [(14, -404), (56, -368), (54, -316), (20, -276), (-26, -286), (-50, -330), (-32, -384)]
_B = [(20, -276), (102, -232), (136, -112), (184, 0), (156, 34), (94, -76), (62, 30), (92, 204), (122, 382), (68, 398), (8, 124), (-16, 262), (-34, 400), (-90, 392), (-70, 214), (-84, 40), (-82, -92), (-104, 46), (-146, 40), (-134, -106), (-102, -238), (-26, -286)]
TETE28, CORPS28 = [(x*K28, y*K28) for x, y in _T], [(x*K28, y*K28) for x, y in _B]
COUPS = [(-30, -140, 67.42), (34, -176, 67.70), (28, -84, 67.79), (-40, -44, 67.88), (16, -10, 67.97)]     # un, puis quatre
def ang(t): return 3.2*(t-66.9)
def etoile(x, y, e, rot, c): return g(f'translate({x:.1f} {y:.1f}) rotate({rot:.0f}) scale({e:.3f})', p('M0 -170Q14 -14 170 0Q14 14 0 170Q-14 14 -170 0Q-14 -14 0 -170Z', c))
def au_ciel(x, y, t): a = math.radians(ang(t)); dx, dy = x-540, y-420; return 540+dx*C(a)-dy*S(a), 420+dx*S(a)+dy*C(a)


@lru_cache(None)
def semis():
    """Les étoiles de fond, sans celles qui passeraient sur son visage ni celles qui brouilleraient la figure."""
    Q = []
    for x, y, r, ph, u in L2._ciel():
        a = math.radians(3.2*4.9); X, Y = 540+x*C(a)-y*S(a), 420+x*S(a)+y*C(a)
        if 470 < X < 740 and 30 < Y < 600 and (r > 4.5 or u <= .5): continue
        Q.append((X, Y, r, ph, u))
    return Q


def fond_etoiles(t):
    q = ''
    for x, y, r, ph, u in semis():
        k = .72+.28*S(3.1*t+ph*3); c = JA if u < .5 and r > 6 or u <= .25 else CR; q += etoile(x, y, .20*k, 12*S(t+ph)-ang(t), c) if r > 6 else el(x, y, r*k, r*k, c)
    return q


def trace28(P, u, w):
    """Le tracé avance d'étoile en étoile."""
    L = [math.dist(a, b) for a, b in zip(P, P[1:])]; r = u*sum(L); d = ''
    for a, b, l in zip(P, P[1:], L):
        if r <= 0: break
        k = min(1, r/l); d += f'M{a[0]:.1f} {a[1]:.1f}L{mix(a[0], b[0], k):.1f} {mix(a[1], b[1], k):.1f}'; r -= l
    return tr(d, CR, w) if d else ''


def ciel28(t, coups=True):
    s = p('M-700 700C-200 520 300 480 700 240S1300 -300 1700 -420V-160C1400 -40 1100 320 760 500S-100 800 -700 980Z', '#13294d'); s = g(f'rotate({3.2*(t-62):.2f} 540 420)', s)
    T, B = [(CX+x, CY+y) for x, y in TETE28+TETE28[:1]], [(CX+x, CY+y) for x, y in CORPS28]; u = _f(65.42, 66.62, t); f = rampe(66.30, 66.95, t); q = fond_etoiles(t)
    if f > 0: q += p(poly(T), PAP, op=.26*f)+p(poly(B), PAP, op=.26*f)
    q += trace28(T, rampe(0, .32, u), 4.5)+trace28(B, rampe(.18, 1, u), 4.5)
    for i, (x, y) in enumerate(T[:-1]+B[1:-1]):
        d = (i/6*.32) if i < 7 else mix(.18, 1, (i-6)/21); al = rampe(d-.04, d+.05, u); k = .80+.20*S(2.9*t+1.7*i); q += el(x, y, 4.2*k, 4.2*k, CR)+(etoile(x, y, (.075+.035*(i % 3 == 0))*al*k, 0, CR) if al > 0 else '')
    for x, y, t0 in COUPS:
        x, y = x*K28, y*K28
        v = t-t0; e = .05+(.095*sort(0, .10, v)+.20*math.exp(-9*max(0, v))*min(1, max(0, v)*30) if v > 0 else 0); q += etoile(CX+x, CY+y, e, 0, JA)
    return s+g(f'rotate({ang(t):.2f} 540 420)', q)


# ------------------------------------------------------------ 27 : la lumière devient sa fenêtre, vue du dehors
def lui27(t):
    """Il part exactement de la fin du 26 ; son bras retombe, il se redresse, et ne bouge plus."""
    b = douce(62.26, 63.10, t); le = mix(-9, 0, b); te = mix(-6+3*S(23*t+1), 7, b); mav = (mix(-230, -34, b)-40*S(math.pi*b), mix(-560, -344, b)); mar = (mix(62, 12, b), mix(-372, -346, b))
    return g('translate(300 1538) scale(-1.36 1.36)', homme(t=t, vide=INK, mav=mav, mar=mar, penche=le, tete=te))


def fenetre27(t):
    """En coordonnées de la cellule."""
    r = douce(62.30, 63.20, t); P = [(mix(a, x, r), mix(b, y, r)) for (a, b), (x, y) in zip(PAN, FEN)]; q = p(poly(P), JA)+clip(poly(P), lui27(t)); h = douce(62.50, 63.25, t); c = rampe(62.9, 63.4, t)
    if h > 0: q += clip(poly(P), ''.join(carre(x-24, 330, 48, 810*h, MUR_N) for x in (220, 380, 540)))
    return q+(f'<path d="M24 364H736V1166H24ZM60 400V1130H700V400Z" fill="#17345f" fill-rule="evenodd" opacity="{c}"/>' if c > 0 else '')


def cellule_nue(t, n):
    """Le mur du 26, qui s'éteint sans bouger : il est déjà le mur de la prison."""
    j = teinte(BF, MUR_N, n); s = carre(-1400, -1400, 4000, 4200, teinte(BL, MUR_N, n))
    for y in range(-60, 1100, 116): s += tr(f'M-20 {y}H1100', j, 6)+''.join(tr(f'M{x+(116 if y//116 % 2 else 0)} {y}v116', j, 6) for x in range(-120, 1160, 232))
    s += p('M676 136H864V344H676Z', teinte(BN, MUR_N, n))+p(poly(L2.LUC), teinte(JA, MUR_N, rampe(62.30, 62.85, t)))+''.join(tr(f'M{x} 150V330', teinte(BN, MUR_N, n), 13) for x in (730, 770, 810))
    return s+carre(-1400, 1130, 4000, 1700, teinte(BN, MUR_N, n))


def prison(t):
    v = teinte(MUR_N, '#0f2342', rampe(63.2, 63.7, t))
    return p('M236 1122V812H700V742H806V1122Z', MUR_N)+p('M224 800H700V814H224ZM690 730H816V744H690Z', '#17345f')+''.join(carre(x-13, 884, 26, 38, v) for x in (300, 374, 447, 593, 666))+carre(738, 800, 30, 44, v)
def rivage(t): return p('M-300 1010H1400V1030H-300Z', LIGNE_N)+p('M-300 1020H1400V1700H-300Z', MER_N)+vagues(t, 1030, 1110, LIGNE_N)+p('M-300 1112Q300 1096 700 1108T1400 1100V2600H-300Z', OMBRE_N)
def cam(X, Y, z, q): return g(f'translate({X:.2f} {Y:.2f}) scale({z:.4f}) translate({-WX27} {-WY27})', q)
def petit(q): return g(f'translate({WX27} {WY27}) scale({1/Z27:.6f}) translate(-380 -765)', q)


def derive(t):
    """Le recul ne s'arrête jamais : il se prolonge, très lentement, jusqu'à la plongée du 29."""
    a, b, c = 63.6, 65.0, .062; u = _f(a, b, t); return math.exp(-c*((b-a)*(u**3-u**4/2)+max(0, t-b)))


def vue27(t):
    z = zoom(Z27, 1, douce(*RECUL27, t))*derive(t); w = (z-1)/(Z27-1); return mix(WX27, 380, w), mix(WY27-HAUT, 765, w), z
def ciel_loin(t): k = derive(t)**.35; return g(f'translate(540 420) scale({k:.5f}) translate(-540 -420)', ciel28(t))


def plan2728(t):
    """Une seule caméra pour tout : le mur, la fenêtre, lui, la prison, le rivage."""
    X, Y, z = vue27(t); n = rampe(62.32, 63.10, t)
    dehors = ciel_loin(t) if z < 9 else ''; mur = petit(cellule_nue(t, n)) if n < 1 else rivage(t)+prison(t)
    return fond(BN)+dehors+cam(X, Y, z, mur+petit(fenetre27(t)))


# ------------------------------------------------------------ 28 → 29 : la caméra replonge vers sa fenêtre, qui devient la flaque de lumière
def plan29n(t):
    k = douce(FLAQUE, 68.62, t); X0, Y0, z0 = vue27(t); z = zoom(z0, 238/21., k); X, Y = mix(X0, 560, k), mix(Y0, 690, k); f = rampe(.35, .95, k); b = rampe(.45, .95, k); P = []
    for a in np.linspace(0, 2*math.pi, 97)[:-1]:
        re = min(20/max(1e-6, abs(C(a))), 22.8/max(1e-6, abs(S(a)))); fl = 21*(1+k*(.07*S(3*a+1+.6*t)+.05*S(5*a-.8*t))); q = z*mix(re, fl, f); P.append((X+q*C(a), Y+q*S(a)))
    s = fond(BN)+(ciel_loin(t) if b < 1 else '')+cam(X, Y, z, rivage(t)+prison(t))+(fond(BF, b) if b > 0 else ''); o = 1-rampe(.40, .80, k)
    s += p(poly(P), JA)+(g('', cam(X, Y, z, petit(fenetre27(t))), o) if o > 0 else '')
    for i, (px, py, r_, a0, ph) in enumerate(foule()):
        d = math.hypot(px-560, py-690); u = 68.24+.38*(1-min(1, d/760))+.05*S(ph*3); o = sort(u, u+.26, t)*(1+amorti(t-u-.12, .10, 9, 26)); dx, dy = 5*S(1.7*t+ph), 5*C(1.4*t+ph); s += parapluie(px+dx, py+dy, r_, a0, o, INK if i % 5 else '#33405c', i, .10*S(1.1*t+ph))
    s += parapluie(548, 716, 128, .2, sort(68.42, 68.66, t), INK, 0, 0); r = random.Random(3)
    if t > 68.3:
        for i in range(120):
            a, b, w = r.uniform(0, 1080), r.uniform(0, 1360), (t*2.3+r.random()) % 1
            if math.hypot(a-560, b-690) > 262 and w < .8: s += goutte(a, b-26*(1-w), 9*(1.3-w), MER) if w < .6 else el(a, b, 26*(w-.6)*5, 26*(w-.6)*4, 'none', MER, 3)
    return s


def episode(t):
    if DEB <= t < FLAQUE: return plan2728(t)
    if FLAQUE <= t < 68.62: return plan29n(t)
    return L13.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
