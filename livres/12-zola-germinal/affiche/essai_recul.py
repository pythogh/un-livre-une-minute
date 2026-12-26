"""ESSAI des plans 1 à 5 : c'est la prise de vue qui fait tout. On est juste derrière Étienne ; la caméra recule tout droit : on était dans la foule, elle entre par les bords parce qu'elle était là.
   Au plan 3 la caméra repart vers lui, la foule reste derrière nous ; devant, quatorze pioches, là depuis la première image, et leurs lanternes s'allument une à une. Personne n'arrive, personne ne part.
   python3 livres/12-zola-germinal/affiche/essai_recul.py <dossier> [début fin]"""
import anim as A
from anim import *
from debut import pioche
# (distance, hauteur au bord de l'image, pas entre deux personnes, où sont les pioches : écart à la route en part de la largeur visible)
TALUS = [(23., 1.25, .42, ()), (16., 1.15, .42, (-.62, -.38, -.20, .24, .44, .66)), (11.6, .95, .42, (-.50, -.25, .27, .52)), (8.4, .62, .42, (-.34, .36, -.66, .70)), ]
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
_T = np.linspace(-2, 12, 2801); _C = gaussian_filter1d(PchipInterpolator([-2, 0, .85, 3.20, 3.55, 5.90, 9.30, 12], [3.4, 3.5, 3.58, -.75, -.75, 4.0, 7.4, 9.8])(_T), 34)
def camera(t):
    """Où est la caméra : elle suit Étienne, recule dans la foule, puis repart vers lui. Un seul mouvement, tout droit."""
    return float(np.interp(t, _T, _C))
A.avance = camera; avance = camera
ease = lambda u: u*u*(3-2*u)
VIT = W_.CADENCE*W_.PAS/W_.HAUT
BUSTE = .60                                                                    # ce qu'on voit de quelqu'un au-dessus de la crête, en hauteurs d'homme
def crete(i, X):
    Z, h, *_ = TALUS[i]; a = abs(X); u = max(0, a-.62)/(.20*Z); s_ = 1 if X > 0 else -1
    return h*(1-math.exp(-u*1.5))+.045*Z**.5*math.sin(X*7/Z**.8+i*2.1+s_)*min(1, u*2)+.02*math.sin(X*19/Z**.8+i)
def ecran(Z, X, Y): return 540+FO.KX*X/Z, F0+FO.KX*(FO.KY/FO.KX-Y)/Z
@functools.lru_cache(None)
def _talus(i, sg, n):
    """Un talus, d'un côté de la route : le dos à peine plus clair, le flanc, des plaques d'ombre et quelques mottes."""
    Z, h, *_ = TALUS[i]; r = random.Random(50+i*2+(sg > 0)); Xm = .66*Z+.8; X = [sg*(.56+(Xm-.56)*(k/46)**1.25) for k in range(47)]; C = [ecran(Z, x, crete(i, x)) for x in X]
    ton = lambda c: teinte(c, NUIT, .40*n); b = ecran(Z, 0, 0)[1]; bas = [(x, b+(5+16*min(1, abs(x-540)/300))*8/Z) for x, _ in C[::-1]]
    f0, f1, f2 = teinte(N[3], N[4], .15+.12*i), teinte(N[4], N[5], .10*i), FO.CLAIR; s = p(poly(C+bas), ton(f0)); H = lambda k: 943/Z*k
    if i == 3: s = p(poly(C+[(C[-1][0], 1420), (C[0][0], 1420)]), ton(f0)) if 0 else s
    s += p(poly(C+[(x, y+H(.035)+H(.05)*abs(math.sin(x/H(1.1)))) for x, y in C[::-1]]), ton(f2))
    for q in range(9):                                                         # les creux : de longues ombres qui suivent la pente
        x = sg*r.uniform(1., Xm*.95); y0 = crete(i, x); v = r.uniform(.25, .8)*y0; l = r.uniform(.25, .6)*(1+Z*.03); P0 = [(-l, 0), (-l*.3, .05), (l*.4, .03), (l, -.03), (l*.3, -.07), (-l*.5, -.05)]; s += clip(poly(C+bas), S([ecran(Z, x+u, y0-v+w+(crete(i, x+u)-y0)*.6) for u, w in P0], ton(f1), n=4))
    for q in range(int(10+Z)): x = sg*r.uniform(.8, Xm); y0 = crete(i, x); v = r.uniform(.12, .95)*y0; a = r.uniform(.012, .035); s += clip(poly(C+bas), p(FO.pli([ecran(Z, x+a*math.cos(k)*r.uniform(.8, 1.2), y0-v+a*.6*math.sin(k)) for k in (0, 1, 2, 3, 4, 5)], 3), ton(J[8])))
    return s
@functools.lru_cache(None)
def _derriere(i):
    """Ce qui est au-dessus de la crête : personne ne se voit au travers du talus."""
    Z = TALUS[i][0]; X = [-.7*Z+1.4*Z*k/160 for k in range(161)]; C = [(u, v+3) for u, v in (ecran(Z, x, crete(i, x)) for x in X)]; return poly(C+[(C[-1][0], -400), (C[0][0], -400)])
OUV = lambda Z: .573*max(0, Z-3.35)+.42                                         # au-delà, on est hors du premier cadre
@functools.lru_cache(None)
def _corps():
    """Quatorze personnes de dos : le haut du corps ; les jambes viennent de la marche."""
    r = random.Random(41); o = []
    for g_ in ('casquette', 'fichu', 'casquette', 'cuir', 'casquette', 'chignon', 'casquette', 'fichu', 'cuir', 'casquette', 'casquette', 'fichu', 'casquette', 'cuir'):
        T_, _ = de_dos_(g_, r); f = g_ in ('fichu', 'chignon'); l = r.uniform(.96, 1.14); b = 136 if f else 112
        C_ = [membre([(0, 5, 5.6), (0, 17, 7)]), forme([(-6, 9), (-17*l, 15), (-24*l, 26), (-22*l, 52), (-21*l, 80), ((-29 if f else -24)*l, b, 1), (0, b+2), ((29 if f else 24)*l, b, 1), (21*l, 80), (22*l, 52), (24*l, 26), (17*l, 15), (6, 9)])]+[membre([(sg*20*l, 27, 7), (sg*(26+r.uniform(-1, 2))*l, 54, 6), (sg*(23+r.uniform(-2, 3))*l, 84, 4.8)]) for sg in (-1, 1)]
        if f: C_.append(forme([(-9, 8), (-27*l, 22), (-29*l, 44), (0, 66), (29*l, 44), (27*l, 22), (9, 8)]))                         # le châle
        o.append((fondu(unary_union([T_, *C_]), .8), f))
    return o
@functools.lru_cache(None)
def _jambes(ph): return W_.de_dos(ph/24, 1., NUIT, largeur=1.12, decale=2.6)
@functools.lru_cache(None)
def _dessous(i): P, _ = _corps()[i]; return G_(P, NUIT), P
@functools.lru_cache(None)
def _foule_dos():
    """Ceux qui marchent derrière lui : une grande masse ouverte en V, la route au milieu. Aucun n'est dans le premier cadre."""
    r = random.Random(29); o = []; Z = 6.3
    while Z > .3:
        for sg in (-1, 1):
            X = max(.80, OUV(Z))+r.uniform(0, .22)
            while X < .60*(Z+1.9)+.5: o.append((Z+r.uniform(-.13, .13), sg*X, r.randrange(14), r.uniform(.94, 1.06), r.random())); X += r.uniform(.43, .56)
        Z -= .56
    return sorted(o, reverse=True)
def quelquun(Z, X, i, k, a, t, y=None, marche=True):
    d = camera(t); z = Z-d
    if z < .75: return ''
    e = FO.KX/z; u = 540+e*X; v = F0+FO.KY/z if y is None else y
    if not -.3*e < u < 1080+.3*e or v-1.1*e > 1400: return ''
    kk = e*k/190; pas_ = t*W_.CADENCE/2+a; jb, (dx, dy, _, ep, _) = _jambes(int(pas_*24)%24) if marche else ('', (0, 0, 0, 0, 0)); q, P = _dessous(i); L = g(f'translate({u:.2f} {v-164*kk:.2f}) translate({dx*1.37*kk:.2f} {dy*1.37*kk:.2f}) rotate({ep*.4:.2f} 0 90) scale({kk:.4f})', q+(lis(i, round(2.6 if e < 160 else 1.9, 1))))
    return (g(f'translate({u:.2f} {v:.2f}) scale({e*k/138:.4f})', jb) if marche else '')+L
@functools.lru_cache(None)
def lis(i, w): return lisere(_corps()[i][0], 0, -w, J[3])
@functools.lru_cache(None)
def _cretes(i):
    r = random.Random(700+i); Z = TALUS[i][0]; o = []
    for rang in (1, 0):
        for sg in (-1, 1):
            X = OUV(Z)+.1+r.uniform(0, .3)
            while X < .60*(Z+1.9)+.5: o.append((sg*X, rang, r.randrange(14), r.uniform(.94, 1.06), r.random())); X += r.uniform(.36, .52)
    return o
@functools.lru_cache(None)
def _pio(i):
    r = random.Random(90+i); o = []
    for q in TALUS[i][3]: pioche(r); a = r.uniform(-7, 7); o.append((q*.573*TALUS[i][0], [scale(rotate(F, a, origin=(0, 0)), .66/140, .66/140, origin=(0, 0)) for F in pioche.formes], r.random()))
    return o
def groupe(i, t):
    Z = TALUS[i][0]; d = camera(t); return ''.join(quelquun(Z, x, c, k, a, t, F0+FO.KX*(FO.KY/FO.KX-crete(i, x)+.34-.07*rang)/(Z-d), False) for x, rang, c, k, a in _cretes(i)) if t < 6.2 else ''
def outils_(i, t, n):
    """Les quatorze pioches et leurs lanternes éteintes, là depuis la première image ; elles s'allument une à une au plan 3."""
    Z = TALUS[i][0]; e = FO.KX/Z; s = ''
    for x, (M_, F), a in _pio(i):
        t0 = 3.55+.075*(Z-8)+.45*a; w = r_(t, t0, t0+.35); u, v = ecran(Z, x, crete(i, x)-.02); q = lambda G, c: G_(translate(scale(G, e, e, origin=(0, 0)), u, v), c); sg = 1 if x > 0 else -1; k = e*.0031; lx, ly = u-sg*e*.13, v-70*k+e*.02; R = e*.20*(1+.03*math.sin(t*5+a*9))*(.5+.5*w)
        c = lampe(round(lx, 1), round(ly, 1), round(k, 3), False).replace(J[2], teinte('#2b3438', J[2], w)).replace(J[0], teinte('#354045', J[0], w)).replace(J[4], teinte('#2b3438', J[4], w))
        s += (g('', halo(round(lx, 1), round(ly+34*k, 1), (R, R*.7), (J[5], J[3]), i), .38*w) if w > 0 else '')+q(M_, '#2b2a22')+q(F, '#11181b')+c
    return s
def talus(t):
    d = camera(t); n = r_(t, T5-.8, T5+.8); s = ''
    for i, (Z, *_) in enumerate(TALUS):
        if Z-d < .75: continue
        hu = groupe(i, t); s += (f'<g clip-path="url(#cr{i})">{hu}</g><clipPath id="cr{i}"><path d="{FO_vers_path(i, d)}"/></clipPath>' if hu else '')+FO.vers(clip(_derriere(i), outils_(i, t, n))+_talus(i, -1, round(n, 2))+_talus(i, 1, round(n, 2)), Z, d)
    return s
@functools.lru_cache(None)
def _ligne(i): Z = TALUS[i][0]; X = [-.75*Z+1.5*Z*k/160 for k in range(161)]; return [(x, crete(i, x)) for x in X]
def FO_vers_path(i, d): Z = TALUS[i][0]-d; C = [(540+FO.KX*x/Z, F0+FO.KX*(FO.KY/FO.KX-y)/Z+2) for x, y in _ligne(i)]; return poly(C+[(C[-1][0], -600), (C[0][0], -600)])
def masse(t): return ''.join(quelquun(Z+(t-1.6)*VIT, X, i, k, a, t) for Z, X, i, k, a in _foule_dos()) if t < 6.2 else ''
A.foule = lambda t: talus(t); A.lui_ = A.lui
def avec(t): return talus(t)+A.lui_(t)+masse(t)
A.foule_et_lui = avec; A.foule = lambda t: talus(t); A.lui = lambda t: A.lui_(t)+masse(t)
A.foule_et_lui = lambda t: talus(t)+A.lui(t)
if __name__ == '__main__':
    a = sys.argv[1:]; rendre(A.dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
