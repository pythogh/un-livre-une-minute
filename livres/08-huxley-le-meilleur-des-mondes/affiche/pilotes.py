"""Livre 8 · pilotes 9, 16, 25 et 26. PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/pilotes.py [début fin]"""
import re, sys
from commun import *
from affiche import _f
OUT = 'out/huxley'


# ------------------------------------------------------------ 9 · Des bébés rampent vers des livres et des roses.
A9, B9 = 18.43, 21.05
def nursery(t, sir=0.):
    """Au ras du sol, derrière eux. sir : la lumière tombe (plan 10)."""
    u = t-A9; av = .22*u; hor = 560; f = 1000
    def sol(z): return hor+640/z
    y0 = sol(7); V = f'M150 {y0}V210Q540 -170 930 210V{y0}Z'; s = fond(NN)
    # la verrière du fond ; derrière, d'autres tours
    s += p(V, VE)+clip(V, p(f'M150 {y0}V330Q540 60 930 330V{y0}Z', VC)+''.join(rect(x, y, w, 700, c) for x, y, w, c in ((170, 330, 96, VE), (290, 250, 74, '#9ccbbd'), (700, 280, 84, '#9ccbbd'), (806, 370, 110, VE)))+''.join(tr(f'M{x} -100V{y0}', BN, 13) for x in (280, 410, 670, 800))+tr(f'M150 236H930M150 470H930', BN, 13))+tr(V[:-1], BF, 30)+tr(V[:-1], BC, 7)
    # murs latéraux, en fuite, presque noirs
    for sg in (-1, 1):
        X = lambda x: 540+sg*x
        s += p(poly([(X(392), y0+4), (X(392), 60), (X(620), -60), (X(620), 1400)]), BN)
        for i, (a, b) in enumerate(((410, 440), (478, 530))): s += p(poly([(X(a), y0+(a-392)*1.6), (X(a), -40), (X(b), -60), (X(b), y0+(b-392)*1.8)]), BF)+p(poly([(X(a), y0+(a-392)*1.6), (X(a), -40), (X(a+6+i*4), -60), (X(a+6+i*4), y0+(a-388)*1.6)]), BC)
    # sol ciré : dalles en perspective, et le jour qui s'y couche
    s += rect(-10, y0, 1100, 900, VN)+p(poly([(170, y0), (910, y0), (1500, 1400), (-420, 1400)]), VF)+p(poly([(300, y0), (780, y0), (960, 1400), (120, 1400)]), VE)+p(poly([(430, y0), (650, y0), (690, 1400), (390, 1400)]), VC)
    for i in range(-9, 10): s += tr(f'M{540+i*68:.0f} {y0:.0f}L{540+i*420:.0f} 1400', VN, 4)
    for i in range(16):
        z = .5*1.22**(i-((u*.9) % 1)); y = sol(z)
        if y0+4 < y < 1400: s += tr(f'M-10 {y:.1f}H1090', VN, min(6, 4/z**.5))
    # un haut-parleur, muet pour l'instant
    s += tr('M60 214H128', NN, 12)+p('M112 196L150 186V244L112 234Z', NN)+p(forme([(148, 190), (196, 168), (236, 134, 1), (250, 214), (236, 300, 1), (196, 264), (148, 242)]), VF)+el(238, 217, 24, 84, VN)+el(243, 217, 15, 60, NN)
    # les livres et les roses, dressés dans la lumière
    q = 1+.07*u; O = [(-236, 5.6, 'l', 0, 1.0), (206, 5.9, 'l', 1, .84), (74, 4.9, 'r', 0, 1.62), (-440, 4.5, 'r', 1, .98), (392, 4.5, 'r', 2, 1.2)]
    miroir = lambda x, y, k, d, o: mets(x, y, k, d, 0, -k*.5).replace('opacity="1"', f'opacity="{o}"', 1)
    for x, z, k, i, e in sorted(O, key=lambda o: -o[1]):
        y = sol(z)+3; X = 540+x*q; d = livre_images(0, i) if k == 'l' else rose(7*S(t*1.7+i*1.3), 250+22*(i % 3))
        s += miroir(X, y, e*q, d, .30)+mets(X, y, e*q, d)
    # les bébés, tous pareils, tous du même pas
    ph = u*7.6
    for z, X in ((3.2, (-430, -236, 214, 410)), (2.1, (-300, 20, 330)), (1.28, (-392, 262)), (.80, (-196, 640))):
        k = .98/z; y = sol(z)+20/z if z > 1 else 1290
        for x in X: d = bebe(ph, z < 2.5); s += miroir(540+x, y-4, k, d, .36)+mets(540+x, y, k, d)
    return s


# ------------------------------------------------------------ 16 · un garçon a grandi autrement. Il s'appelle John.
A16, B16, NOM = 33.41, 36.59, 35.29
def mesa(x0, x1, y0, y1, c, cl, om, seed=1):
    r = random.Random(seed); n = 9; T = [(x0+(x1-x0)*i/n, y0+r.uniform(-7, 7)) for i in range(n+1)]; d = 'M'+f'{x0-46:.0f} {y1:.0f}L'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in T)+f'L{x1+52:.0f} {y1:.0f}Z'
    s = p(d, c); r = random.Random(seed+5); y = y0+12
    m = ''.join(p(f'M{x:.0f} {y0-10:.0f}L{x+r.uniform(10, 24):.0f} {y0-10:.0f}L{x+r.uniform(14, 34):.0f} {y1:.0f}H{x-r.uniform(4, 14):.0f}Z', om) for x in np.arange(x0-20, x1+30, 46))
    return s+clip(d, m+p(f'M{x0-60:.0f} {y0+(y1-y0)*.52:.0f}Q{(x0+x1)/2:.0f} {y0+(y1-y0)*.44:.0f} {x1+60:.0f} {y0+(y1-y0)*.52:.0f}V{y0+(y1-y0)*.60:.0f}Q{(x0+x1)/2:.0f} {y0+(y1-y0)*.52:.0f} {x0-60:.0f} {y0+(y1-y0)*.60:.0f}Z', cl))


def reserve(t):
    u = t-A16; k = _f(A16, B16, t); bas = douce(A16-.2, B16+.1, t); sx, sy = 640, mix(300, 398, bas); hor = 486; z = 1+.05*k
    ciel, ciel2 = teinte(BL, BF, bas), teinte(BC, BL, bas)
    s = fond(ciel)+p(f'M-10 {hor}V330C200 280 420 316 640 268S980 250 1100 214V{hor}Z', ciel2)
    s += el(sx, sy, 236, 236, teinte(BC, '#5b8dbd', bas), op=1)+el(sx, sy, 172, 172, PC)
    for i, (x, y, l) in enumerate(((170, 150, 210), (880, 96, 170), (420, 214, 120))): X = x+14*u; s += p(f'M{X-l} {y}C{X-l*.4:.0f} {y-26} {X+l*.2:.0f} {y-2} {X+l*.5:.0f} {y-14}S{X+l:.0f} {y-6} {X+l*1.1:.0f} {y+2}C{X+l*.4:.0f} {y+12} {X-l*.4:.0f} {y+10} {X-l} {y}Z', VC)
    # falaises, et le village sur l'une d'elles
    s += mesa(-60, 236, 330, hor+16, VF, VE, VN, 3)+mesa(884, 1130, 366, hor+16, VF, VE, VN, 4)
    v = ''
    for x, w, h in ((22, 74, 34), (84, 60, 58), (132, 66, 30), (100, 40, 82)): v += rect(x, 334-h, w, h+4, PF)+rect(x, 334-h, 13, h+4, PC)+rect(x+w*.5, 334-h+12, 9, 13, NO)
    s += v+tr('M196 332L184 292M208 332L196 292M194 322L204 320M190 308L201 306', NO, 4)
    s += mesa(300, 420, 430, hor+12, VN, VF, NO, 8)
    # le sable, et ses vagues
    s += rect(-10, hor, 1100, 900, PA)+p(f'M-10 {hor}H1100V{hor+34}Q800 {hor+58} 540 {hor+40}T-10 {hor+62}Z', PC)
    for i, (y, a, c) in enumerate(((620, 20, PF), (760, 30, PF), (930, 42, PF), (1150, 60, PF))): s += p(f'M-10 {y}C240 {y-a} 420 {y+a*.7:.0f} 640 {y-a*.2:.0f}S980 {y-a:.0f} 1100 {y-a*.4:.0f}V{y+a*.5:.0f}C960 {y-a*.3:.0f} 800 {y+a*.4:.0f} 640 {y+a*.5:.0f}S240 {y+a*.1:.0f} -10 {y+a*.6:.0f}Z', c)
    # la clôture qu'on vient de franchir, au loin
    P = [(x, hor+20+abs(x-540)*.10) for x in range(-20, 1120, 95)]
    # le rocher, puis lui, minuscule contre le soleil ; son ombre vient jusqu'à nous
    fx, fy = 640, 548; h = rampe(NOM-.35, NOM+.75, t); vent = 7*S(t*6.1)+5*S(t*9.7+1)
    L = mix(250, 700, bas)*mix(.86, 1.06, h)
    def ombre(x, y):
        d = max(0, -y)/mix(306, 420, h); return fx-6-74*d*L/700+x*mix(.50, 1.62, d)*(L/700)**.55, fy+2+L*(d*.72+.28*d*d)
    J = lissage(john(h, vent*.5), 5); O = []
    for a, b in zip(J, J[1:]+J[:1]): O += [ombre(mix(a[0], b[0], j/3), mix(a[1], b[1], j/3)) for j in range(3)]
    s += p(poly(O), NO)
    for X, Y, K in ((fx+168, fy+40, 1.), (fx-250, fy+4, .55)):         # deux rochers, chacun avec son ombre
        s += mets(X, Y, K, p('M-92 -6L-120 74L-84 112L-10 96L64 116L70 60L96 0Z', NO)+p('M-100 4L-88 -34L-50 -78L-8 -70L30 -92L66 -40L104 -6L70 14L-20 10L-60 18Z', VN)+p('M-88 -34L-50 -78L-8 -70L30 -92L50 -64L6 -48L-40 -46Z', VE)+p('M50 -64L66 -40L104 -6L70 14L38 -14Z', VF)+tr('M6 -48L-4 6M38 -14L6 -48', NO, 5))
    s += mets(fx, fy+4, .40, p(poly(lissage(john(0, vent*1.6), 6)), NO))
    for i, (x, y) in enumerate(P):
        if not 480 < x < 800: s += p(f'M{x-4} {y+10:.0f}L{x-3} {y-46:.0f}H{x+4}L{x+5} {y+10:.0f}Z', NO)
    for a, b in zip(P, P[1:]):
        if not (480 < a[0] < 800 or 480 < b[0] < 800): s += ''.join(tr(f'M{a[0]} {a[1]-q:.0f}Q{(a[0]+b[0])/2} {(a[1]+b[1])/2-q+5:.0f} {b[0]} {b[1]-q:.0f}', NO, 2.5) for q in (38, 20))
    # une plante sèche tout près, la poussière qui passe
    for j in range(9): a = -1.25+j*.3; l = 190+44*S(j*2.1); w = vent*.8+6*S(t*3+j); s += p(f'M{112+j*5} 1370Q{112+j*5+l*.4*S(a):.0f} {1370-l*.6:.0f} {118+l*S(a)+w:.0f} {1370-l*C(a)*1.25:.0f}Q{130+j*5+l*.45*S(a):.0f} {1370-l*.55:.0f} {134+j*5} 1370Z', (VN, VF, VN)[j % 3])
    r = random.Random(9)
    for i in range(34):
        y = r.uniform(520, 1330); e = (y-420)/420; x = (r.uniform(0, 1300)+t*r.uniform(200, 380)*e) % 1300-110; l = r.uniform(18, 46)*e; s += tr(f'M{x:.0f} {y+6*S(t*3+i):.0f}q{l/2:.0f} {-5*e:.0f} {l:.0f} 0', (PC, PF, PN)[i % 3], 2.2+2.4*e)
    return g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', s)


# ------------------------------------------------------------ 25 · John les jette par la fenêtre.  26 · On le conduit devant l'Administrateur,
A25, A26, B26 = 55.25, 57.16, 58.94
PASSE = 56.95                                                   # les comprimés deviennent les lampes de la cage d'ascenseur
FEN, ZM, L_ = 8.0, 2.6, 1.75                                   # hauteur de la fenêtre, distance de la façade, demi-largeur de la cage
VIT = 11.                                                       # vitesse commune : chute des comprimés, montée de l'ascenseur
PAS = 1.9
def montee(t):
    """Chemin parcouru par l'ascenseur, en mètres ; il ralentit et s'arrête."""
    a, b = 57.62, 58.42; u = min(t, a)-PASSE; m = VIT*u
    if t > a: v = min(t, b)-a; T = b-a; m += VIT*(v-v*v/(2*T))
    return m
ARRET = montee(99)
def tangage(t): return mix(-66, 0, douce(57.3, 58.6, t))+mix(0, -8, douce(A25, 57.2, t))*(1-douce(57.3, 58.6, t))


def _pluie():
    """Chaque comprimé : instant du jet, dérive, tournoiement, et la place de lampe qu'il rejoindra."""
    r = random.Random(12); out = []
    for i in range(150):
        t0 = A25+.02+1.35*(i/150)**.9; out.append(dict(t0=t0-.35, x=1.55+r.uniform(-.14, .2), vx=r.gauss(-.5, .62), vz=-r.uniform(.3, 1.75), v0=r.uniform(-1.4, .6), w=r.uniform(3, 9)*r.choice((-1, 1)), a=r.uniform(0, 6), b=r.uniform(-1, 1), k=None))
    return out
PLUIE = _pluie()
def _chute(c, t):
    u = t-c['t0']
    if u < 0: return None
    y = FEN-.55+c['v0']*u-min(4.2*u*u, 4.2*1.3**2+VIT*max(0, u-1.3)) if u > 1.3 else FEN-.55+c['v0']*u-4.2*u*u
    return np.array([c['x']+c['vx']*u, y, ZM+c['vz']*min(u, 1.5)-.15])
RAILS = [(-L_, ZM-.3), (L_, ZM-.3), (-L_, -1.6), (L_, -1.6)]
def lampe(j, i, t): x, z = RAILS[j]; return np.array([x, 1.6+i*PAS-montee(t), z])
def _places():
    """À chaque lampe visible au passage, le comprimé le plus proche."""
    T = PASSE; lib = [c for c in PLUIE if _chute(c, T) is not None]
    for i in range(-1, 4):
        for j in range(4):
            if not lib: return
            q = lampe(j, i, T); c = min(lib, key=lambda c: np.linalg.norm((_chute(c, T)-q)*(1, .8, 1))); c['k'] = (j, i); lib.remove(c)
_places()


def facade(cam, t, nuit):
    """nuit : 0 dehors, 1 la façade s'est éteinte."""
    c = lambda a: teinte(a, NN, nuit); s = ''
    s += cam.cote(-7, 7, -2, 24, ZM+.3, c(BF))
    for i in range(-4, 6):                                     # pilastres et fenêtres rondes par le haut, comme des flacons
        x = i*1.75-.875; s += cam.cote(x-.16, x+.16, -2, 24, ZM+.12, c(BL))+cam.flanc(x+.16 if x < 0 else x-.16, -2, 24, ZM+.12, ZM+.3, c(BN))
    for e in range(0, 8):
        y = 1.0+e*2.9; s += cam.cote(-7, 7, y-.62, y-.42, ZM+.05, c(BC))+cam.plat(-7, 7, y-.62, ZM+.05, ZM+.3, c(BN))
        for i in range(-3, 4):
            x = i*1.75; ici = i == 0 and e == 2
            if ici: continue
            arc = [(x+.5*C(a), y+1.15+.5*S(a), ZM+.29) for a in np.linspace(0, PI, 12)]; s += cam.face([(x+.5, y-.1, ZM+.29)]+arc+[(x-.5, y-.1, ZM+.29)], c(NO))
            arc = [(x+.42*C(a), y+1.13+.42*S(a), ZM+.31) for a in np.linspace(0, PI, 12)]; s += cam.face([(x+.42, y, ZM+.31)]+arc+[(x-.42, y, ZM+.31)], c(VN if (i*3+e) % 4 else VF))
    for sg in (-1, 1):                                         # les tours voisines, plus sombres
        s += cam.flanc(sg*5.2, -2, 34, -6, ZM-.4, c(BN))+cam.cote(min(sg*5.2, sg*12), max(sg*5.2, sg*12), -2, 34, ZM-.4, c(NO))
        for e in range(12):
            for q in range(3): zz = 1.6-q*2.1; s += cam.flanc(sg*5.18, 1+e*2.6, 2.3+e*2.6, zz-.5, zz+.5, c(VF if (e*5+q*3) % 7 == 0 else NO))
    return s


def fenetre(cam, t, nuit):
    y = 1.0+2*2.9; c = lambda a: teinte(a, NN, nuit); s = ''
    A = lambda r, z: [(r*C(a), y+1.15+r*S(a), z) for a in np.linspace(0, PI, 16)]
    s += cam.face([(.92, y-.1, ZM+.27)]+A(.92, ZM+.27)+[(-.92, y-.1, ZM+.27)], c(BC))+cam.face([(.80, y-.1, ZM+.28)]+A(.80, ZM+.28)+[(-.80, y-.1, ZM+.28)], c(PC))
    # lui, noir dans la lumière, penché dehors ; la boîte bascule
    b = rampe(A25-.35, A25+.35, t); bal = .05*S(t*9); z = ZM-.12
    J = [(-.34, -.1), (-.40, .42), (-.34, .70), (-.13, .82), (-.17, .92), (-.18, 1.10), (-.08, 1.24), (.08, 1.27), (.22, 1.24), (.40, 1.32), (.30, 1.18), (.42, 1.10), (.22, 1.03), (.14, .90), (.13, .82), (.34, .70), (.40, .42), (.34, -.1)]
    P = lissage([(x+bal*(yy > .3)*(1+.8*(x > .2 and yy > 1)), yy) for x, yy in J], 6); s += cam.face([(x*1.12-.08, y+yy*1.36, z+.24*(1-min(1, max(0, yy)))) for x, yy in P], c(NO))
    a = mix(-.3, -1.05, b)+bal*.6; bx, by = 1.34, y+.92; ex, ey = C(a), S(a); zb = z-.30     # à bout de bras, sur le côté, renversée
    B = lambda u_, v_, w_: (bx+u_*ex-v_*ey, by+u_*ey+v_*ex, zb+w_)
    F = lambda L, k_: cam.face([B(*q_) for q_ in L], c(k_))
    s += cam.face([(.24, y+.96, z), (.18, y+.66, z), (1.10, y+.78, zb), (1.14, y+.96, zb)], c(NO))
    s += F([(-.30, -.24, .5), (.34, -.24, .5), (.34, .24, .5), (-.30, .24, .5)], PF)+F([(-.30, -.24, 0), (.34, -.24, 0), (.34, -.24, .5), (-.30, -.24, .5)], PN)+F([(-.30, -.24, 0), (.34, -.24, 0), (.34, .24, 0), (-.30, .24, 0)], PA)+F([(-.30, -.05, -.005), (.34, -.05, -.005), (.34, .07, -.005), (-.30, .07, -.005)], VE)+F([(.34, -.24, 0), (.34, .24, 0), (.34, .24, .5), (.34, -.24, .5)], NO)
    s += cam.face([(1.06, y+.99, zb-.02), (1.06, y+.76, zb-.02), (1.24, y+.80, zb-.02), (1.24, y+.98, zb-.02)], c(NO))
    return s+cam.cote(-1.02, 1.02, y-.24, y-.12, ZM+.06, c(PA))+cam.plat(-1.02, 1.02, y-.24, ZM+.06, ZM+.3, c(PN))


def cage(cam, t, jour):
    """La cage d'ascenseur ; jour : les murs prennent la lumière des lampes."""
    m = montee(t); c = lambda a: teinte(NN, a, jour); L = L_+.12; av, ar = ZM-.18, -1.72; top = 60; s = ''
    s += cam.cote(-L, L, -4, top, av, c(BN))+cam.flanc(-L, -4, top, ar, av, c(BF))+cam.flanc(L, -4, top, ar, av, c(BF))+cam.cote(-L, L, -4, top, ar, c(BN))
    for i in range(-3, 30):
        y = 2.55+i*PAS*2-m
        if -4 < y < 46:
            for sg in (-1, 1): s += cam.flanc(sg*L, y-.09, y+.09, ar, av, c(BL))
            s += cam.cote(-L, L, y-.09, y+.09, av, c(BL))+cam.cote(-L, L, y-.09, y+.09, ar, c(BL))
    for x in (-L, L):
        for z in (av, ar): s += cam.cote(x-(.13 if x > 0 else 0), x+(.13 if x < 0 else 0), -4, top, z-.01*(1 if z > 0 else -1), c(NO))
    return s


def bureau(cam, y0, t):
    """Ce que découvre la porte : une pièce très claire, un haut fauteuil de dos, la ville."""
    k = ZM; s = cam.cote(-6, 6, y0-.02, y0+6, k+11, VE)+cam.plat(-6, 6, y0, k-.1, k+11, VC)+cam.plat(-6, 6, y0+5.2, k-.1, k+11, VF)+cam.flanc(-6, y0, y0+5.2, k, k+11, VF)+cam.flanc(6, y0, y0+5.2, k, k+11, VF)
    s += cam.cote(-4.4, 4.4, y0+.7, y0+4.6, k+10.9, PC)
    r = random.Random(5); x = -4.4
    while x < 4.3: w = r.uniform(.4, .9); h = r.uniform(.6, 2.3); s += cam.cote(x, min(4.4, x+w), y0+.7, y0+.7+h, k+10.85, (VC, VE, BC)[r.randrange(3)]); x += w+r.uniform(.05, .3)
    for x in (-4.4, -2.2, 0, 2.2, 4.4): s += cam.cote(x-.07, x+.07, y0+.7, y0+4.6, k+10.8, BF)
    s += cam.cote(-4.5, 4.5, y0+.55, y0+.72, k+10.7, BF)+cam.plat(-1.0, 1.0, y0+.01, k, k+7, VE)
    z = k+6.6; D = lambda e, zz: [(x*e, y0+y*1.0, zz) for x, y in lissage([(-.62, .5, 1), (-.70, 1.4), (-.66, 2.3), (-.36, 2.72), (.36, 2.72), (.66, 2.3), (.70, 1.4), (.62, .5, 1)], 8)]
    s += cam.cote(-1.9, 1.9, y0+.95, y0+1.08, z+1.4, BN)+cam.cote(-1.8, 1.8, y0, y0+.95, z+1.42, BF)
    s += cam.cote(-.06, .06, y0+.05, y0+.6, z, NN)+cam.cote(-.5, .5, y0, y0+.09, z, NN)+cam.face(D(1., z+.2), NN)+cam.face(D(1., z), BN)+cam.face([(x*.86, y0+.12+(y-y0)*.93, zz-.01) for x, y, zz in D(1., z)], BF)
    for x in (-.22, .22): s += cam.cote(x-.012, x+.012, y0+.75, y0+2.4, z-.02, BN)
    return s


def porte(cam, t):
    """Deux vantaux épais, qui coulissent dans le mur de la cage."""
    y0 = 1.6-1.62+ARRET-montee(t); o = douce(58.36, 59.05, t); hh, l = 2.9, 1.0; av = ZM-.18; s = ''
    if cam.pol([(-1.4, y0+hh+.3, av), (1.4, y0+hh+.3, av), (1.4, y0, av), (-1.4, y0, av)]) == []: return ''
    ou = poly(cam.pol([(-l, y0, av), (l, y0, av), (l, y0+hh, av), (-l, y0+hh, av)])) if o > 0 else ''
    s += cam.cote(-l-.24, l+.24, y0-.1, y0+hh+.26, av-.02, VF)+cam.cote(-l-.16, l+.16, y0-.1, y0+hh+.17, av-.03, VE)
    if o > 0: s += clip(ou, bureau(cam, y0, t))
    v = ''
    for sg in (-1, 1):
        x0 = sg*o*l*.97; x1 = sg*(l*(1+o)+.12); a, b = sorted((x0, x1)); z = av+.10
        v += cam.cote(a, b, y0-.15, y0+hh+.2, z, BL)
        if o > .002: v += cam.flanc(x0, y0-.15, y0+hh+.2, z, z+.26, PF)
        for yy, h_ in ((.22, .72), (1.12, 1.55)):                          # panneaux arrondis, en creux, et leur arête claire
            xa, xb = (a+.17, b-.29) if sg > 0 else (a+.29, b-.17); v += cam.cote(xa, xb, y0+yy, y0+yy+h_, z-.005, BN)+cam.cote(xa+.05, xb-.02, y0+yy, y0+yy+h_-.05, z-.01, BF)
        X = x0+sg*.085; v += cam.cote(X-.028, X+.028, y0+1.0, y0+1.75, z-.06, NN)+cam.cote(X-.018, X+.004, y0+1.02, y0+1.73, z-.065, PA)
    if ou: s += clip(ou, v)
    else: s += clip(poly(cam.pol([(-l, y0, av), (l, y0, av), (l, y0+hh, av), (-l, y0+hh, av)])), v)
    return s+cam.cote(-.34, .34, y0+hh+.36, y0+hh+.52, av-.05, NN)+comprime(cam, (0, y0+hh+.44, av-.06), (0, 0, -1), .05, .2)


def cabine(cam, jour):
    """Le toit de verre et ses montants, qui bougent avec nous."""
    c = lambda a: teinte(NN, a, jour); y = 3.4; r = 1.15; zc = .45; s = ''; N = 72
    A = [(r*C(a), y, zc+r*S(a)) for a in np.linspace(0, 2*PI, N, endpoint=False)]; B = [(1.13*x, y+.0, zc+(z-zc)*1.13) for x, _, z in A]; D = [(x, y+.16, z) for x, _, z in A]
    for i in range(N): j = (i+1) % N; s += cam.face([A[i], A[j], D[j], D[i]], c(VN))+cam.face([A[i], A[j], B[j], B[i]], c(VF))
    for a in (PI/4, 3*PI/4):
        n = (-S(a)*.045, C(a)*.045); q = lambda e, m: (e*r*C(a)+m*n[0], y+.05, zc+e*r*S(a)+m*n[1]); s += cam.face([q(-1, -1), q(1, -1), q(1, 1), q(-1, 1)], c(VF))
    s += cam.face([(-.02, y, zc), (.02, y, zc), (.02, 50, zc), (-.02, 50, zc)], c(VC))+cam.face([(.16*C(a), y, zc+.16*S(a)) for a in np.linspace(0, 2*PI, 20)], c(VC))+cam.face([(.09*C(a), y-.01, zc+.09*S(a)) for a in np.linspace(0, 2*PI, 20)], c(VN))
    return s


def _nuit(svg, jour):
    """La porte est là depuis le début, tout en haut : elle sort du noir avec les murs."""
    return svg if jour >= 1 else re.sub(r'#[0-9a-f]{6}', lambda m: teinte(NN, m[0], jour), svg)


def jet(t):
    nuit = rampe(56.45, 56.95, t); jour = rampe(57.0, 57.5, t); cam = Cam((0, 1.6, mix(-1.0, 0, douce(A25, 57.1, t))), tangage(t), 0, f=mix(1240, 940, rampe(56.5, 57.6, t)))
    if nuit < 1: s = fond(teinte(BC, NN, nuit))+p('M-10 -10H1100V250C800 130 420 330 -10 190Z', teinte(VE, NN, nuit))+facade(cam, t, nuit)+fenetre(cam, t, nuit)
    else: s = fond(NN)+cage(cam, t, jour)
    if jour > 0: s += _nuit(porte(cam, t), jour)
    L = []; k = rampe(56.35, PASSE+.12, t); K = set()
    for c in PLUIE:
        q = _chute(c, t)
        if q is None: continue
        n = np.array([C(c['a']+c['w']*(t-A25)), .55*c['b']+.4, S(c['a']+c['w']*(t-A25))]); r = .125
        if c['k']:
            K.add(c['k']); j = c['k'][0]; q = q*(1-k)+lampe(*c['k'], t)*k; m = np.array([-np.sign(RAILS[j][0]), -.35*(1-rampe(57.4, 58, t)), 0]); n = n*(1-k)+m*k*(1 if n@m > 0 else -1)*1.; r = mix(.125, .17, k)
        elif q[1] < -3: continue
        L.append((cam.z(q), q, n, r))
    if t > PASSE-.12:
        for j in range(4):
            for i in range(-1, 26):
                if (j, i) not in K:
                    q = lampe(j, i, t)
                    r = .17*sort(PASSE-.12+i*.022, PASSE+.10+i*.022, t)
                    if r > .02 and cam.z(q) > .3: L.append((cam.z(q), q, np.array([-np.sign(RAILS[j][0]), -.35*(1-rampe(57.4, 58, t)), 0]), r))
    L.sort(key=lambda x: -x[0])
    s += ''.join(comprime(cam, q, n, r, tons=(PC, PA, PN)) for z, q, n, r in L if z > .3)
    return s+(cabine(cam, jour) if jour > 0 else '')


def dessin(t):
    if t < 30: return nursery(t)
    if t < 50: return reserve(t)
    return jet(t)
if __name__ == '__main__':
    if sys.argv[1:2] == ['essai']: rendre(dessin, OUT+'-essai', 0, 0, motifs=MOTIFS, instants=list(map(float, sys.argv[2:])))
    else:
        for a, b in ([tuple(map(float, sys.argv[1:3]))] if len(sys.argv) > 2 else ((A9, B9), (A16, B16), (A25, B26))): rendre(dessin, OUT, a, b, motifs=MOTIFS)
